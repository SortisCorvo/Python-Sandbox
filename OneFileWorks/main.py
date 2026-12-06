import tweepy
import google.generativeai as genai
import time
from datetime import datetime

# ========== 你的密钥（已填入）==========

# 初始化 tweepy Client (v2，用于搜索和发推)
client = tweepy.Client(
    consumer_key=TWITTER_API_KEY,
    consumer_secret=TWITTER_API_SECRET,
    access_token=TWITTER_ACCESS_TOKEN,
    access_token_secret=TWITTER_ACCESS_TOKEN_SECRET,
    bearer_token="AAAAAAAAAAAAAAAAAAAAAC5L9wEAAAAAtN1jucYYifjUrDIOpFsr7oBt97s%3DrFCDy2TadUUOB21ffjtZUrcKYdogzn5a5Cu3T8XFEDdyheyFg0"
)

# 初始化 Gemini
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 记录已回复的推文ID
replied_ids = set()
try:
    with open("replied_v2.txt", "r") as f:
        for line in f:
            replied_ids.add(line.strip())
except FileNotFoundError:
    pass

def generate_reply(question):
    prompt = f"你是推特上的一个友好聊天机器人，用自然亲切的语气回复用户。用户说：{question}"
    response = model.generate_content(prompt)
    return response.text.strip()

def check_mentions_via_search():
    try:
        # 搜索提及机器人的推文，排除机器人自己发的
        query = f"@{BOT_USERNAME} -from:{BOT_USERNAME}"
        tweets = client.search_recent_tweets(
            query=query, 
            max_results=10,
            tweet_fields=['author_id', 'text']
        )
        if not tweets.data:
            return
        
        for tweet in tweets.data:
            if str(tweet.id) in replied_ids:
                continue
            
            # 获取推文作者用户名
            author = client.get_user(id=tweet.author_id, user_fields=['username'])
            if not author.data:
                continue
            
            # 提取用户消息（去掉 @机器人）
            user_msg = tweet.text.replace(f"@{BOT_USERNAME}", "").strip()
            if not user_msg:
                continue
            
            print(f"[{datetime.now()}] 收到: {user_msg}")
            reply_text = generate_reply(user_msg)
            if len(reply_text) > 280:
                reply_text = reply_text[:277] + "..."
            
            # 回复
            client.create_tweet(
                text=f"@{author.data.username} {reply_text}",
                in_reply_to_tweet_id=tweet.id
            )
            
            replied_ids.add(str(tweet.id))
            with open("replied_v2.txt", "a") as f:
                f.write(f"{tweet.id}\n")
            print(f"回复: {reply_text}\n")
            time.sleep(5)
    except Exception as e:
        print(f"出错: {e}")

if __name__ == "__main__":
    print("机器人启动，每30秒检查一次...")
    while True:
        check_mentions_via_search()
        time.sleep(30)