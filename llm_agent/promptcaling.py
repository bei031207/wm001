import pyautogui
import time
from openai import OpenAI
import json

# 准备工作1：定义工具函数
def screen_shot(save_path):    # 
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save(save_path)
        return '截屏已保存 '
    except Exception as e:
        return f'截屏出错: {str(e)}'

def write_txt(text):    # 
    try:
        time_current = str(int(time.time()))
        file_name = '../data/txt/' + time_current + '.txt'  # 保存文本到本地
        with open(file_name, 'w', encoding='utf-8') as f:
            f.write(text) 
        return '文本已保存 ' 
    except Exception as e:
        return f'保存文本出错: {str(e)}'

# 准备工作2：定义工具列表
tools_list = [
    {
        'type':'function',  # 工具类型是一个函数
        'function':{    # 函数的具体信息
            'name':'screen_shot',   # 函数名称
            'description':'截取当前屏幕并保存到指定路径',  # 函数描述
            'parameters':{  # 函数参数
                'type':'object',
                'properties':{      # 参数
                    'save_path':{       # 参数1
                        'type':'string',    # 参数1的类型
                        'description':'图片保存路径'    # 参数1的描述
                    }
                },
                'required':['save_path']  # 必须包含的参数
            }
        }
    },
    {
        'type':'function',  # 工具类型是一个函数
        'function':{    # 函数的具体信息
            'name':'write_txt',   # 函数名称
            'description':'将文本保存到本地txt文件',  # 函数描述
            'parameters':{  # 函数参数
                'type':'object',
                'properties':{      # 参数
                    'text':{       # 参数1
                        'type':'string',    # 参数1的类型
                        'description':'要保存的文本'    # 参数1的描述
                    }
                },
                'required':['text']  # 必须包含的参数
            }
        }
    }
]

# 准备工作3：大模型
url = 'https://api.deepseek.com'
api_key = 'sk-9cc79d17dec3438e92ef90db423e20c1'
model_name = 'deepseek-chat'
client = OpenAI(api_key=api_key, base_url=url)
messages = []

# 准备提示词模板
prompt = '''
一：你是一个智能体，你可以根据工作列表和用户需求做出决策

二：你的任务是根据用户的输入以及工具列表，决定调用哪个工具，并且从用户需求中抽出相应的参数

三：你必须严格按照我给定的示例模板进行输出，不要输出其他无关内容，如‘‘‘json’’’

{{
'function_name':'weather_index',
'function_args':{{'city':'14001'}}
}}

如果不需要调用任何工具，则输出
None

四：工具列表如下
{tools_list}

五：用户输入如下：
'''.format(tools_list=tools_list)

# 一:感知
query = '帮我将如下文本保存本地，文本如下：没五行话题萨蒂啊是德国人回帖拿分工中低'  # 用户输入
message = {'role':'user','content':prompt + query}   # 用户消息
messages.append(message)    # 将用户消息添加到消息列表
response = client.chat.completions.create(
    model=model_name,   # 使用的模型名称
    messages=messages,  # 消息列表
)
print('第一次回复:',response)  # 输出模型响应



# 二:规划(决定调用哪些工具及其参数
if response.choices[0].message.content:
    result = json.loads(response.choices[0].message.content)  # 解析模型回复 
    function_name = result['function_name']    # 获取工具名称
    function_args = result['function_args']  # 获取工具参数
    print('决策结果如下:')
    print('调用工具:',function_name)  # 输出调用的工具名称
    print('工具参数:',function_args)  # 输出调用的工具参数

# 三:执行(根据决策结果执行对应工具)
if function_name == 'screen_shot':   # 如果工具名称是截屏
    result = screen_shot(**function_args)  # 调用截屏函数
if function_name == 'write_txt':   # 如果工具名称是写文本
    result = write_txt(**function_args)  # 调用写文本函数
print('工具执行结果:',result)  # 输出工具执行结果


# 四:观察(将工具执行结果反馈给大模型)
prompt_new = '''
你的任务是根据用户输入以及工具的执行结果给出最终回复，
用户输入是：{query}
工具执行结果是：{result}
'''.format(query=query,result=result)
message = {'role':'user','content':prompt_new}   # 用户消息
messages = []
messages.append(message)    # 将用户消息添加到消息列表
response = client.chat.completions.create(
    model=model_name,   # 使用的模型名称
    messages=messages,  # 消息列表
)
result = response.choices[0].message.content  # 获取模型最终回复内容
print('最终回复:',result)  # 输出模型最终回复内容
