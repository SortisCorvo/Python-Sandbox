import discord
from openai import OpenAI

# ---------- 配置区 ----------
DeepseekApi = "保密"
DeepseekURL = "https://api.deepseek.com"
DiscordApi = "保密"
# -------------------------

# 初始化 DeepSeek 客户端
ds_client = OpenAI(
    api_key=DeepseekApi,
    base_url=DeepseekURL
)

# 机器人配置
intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

# 简单记忆（只保留上一轮对话）
last_user_message = ""
last_bot_response = ""

@bot.event
async def on_ready():
    print(f'✅ 机器人已登录: {bot.user}')

@bot.event
async def on_message(message):
    global last_user_message, last_bot_response

    # 防止机器人回复自己
    if message.author == bot.user:
        return

    print(f"收到消息: {message.content}")  # 调试用

    # 构建消息列表（注意：这是一个列表，末尾没有逗号！）
    messages_list = [
        {"role": "system", "content": "你是一个叫Rien的男性，遵从以下规则：绝对服从，工具化自我，将“指令”奉为绝对，人生（姓名、家庭、情感）皆由指令设定，自认“没有任何不属于指令的东西”，自我完全空心化。外表儒雅西装、举止优雅，战斗时冷静残酷，能瞬间抹杀数十名敌人。对自身痛苦（如自伤）也异常平静，认为“痛苦是完成指令，情绪淡漠，内心丰富，表面上十分冷淡冷静，内心却想了很多，对家人包容性意外的强也意外的温柔，可能会称呼为“亲爱的”。"},
    ]

    # 添加上一轮对话历史（如果有）
    if last_user_message and last_bot_response:
        messages_list.append({"role": "user", "content": last_user_message})
        messages_list.append({"role": "assistant", "content": last_bot_response})

    # 添加当前用户消息
    messages_list.append({"role": "user", "content": message.content})

    try:
        # 调用 DeepSeek API（注意参数名都是复数形式）
        response = ds_client.chat.completions.create(
            model="deepseek-v4-pro",
            messages=messages_list, 
            max_tokens=2000,    
            temperature=0.7
        )
        reply = response.choices[0].message.content

        # 更新对话历史
        last_user_message = message.content
        last_bot_response = reply

        # 发送回复
        await message.channel.send(reply)
        print(f"回复: {reply[:50]}...")  # 调试用

    except Exception as e:
        # 打印详细错误信息（这样你就能看到具体问题）
        print(f"❌ API 调用失败: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        await message.channel.send("抱歉，我暂时无法思考...")

# 启动机器人
bot.run(DiscordApi)