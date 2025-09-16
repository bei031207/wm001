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

# 一:感知
query = '帮我截图,保存在../data/image/222.png'  # 用户输入
message = {'role':'user','content':query}   # 用户消息
messages.append(message)    # 将用户消息添加到消息列表
response = client.chat.completions.create(
    model=model_name,   # 使用的模型名称
    messages=messages,  # 消息列表
    tools=tools_list,   # 提供工具列表
)
print('第一次回复:',response)  # 输出模型响应

# 二:规划(决定调用哪些工具及其参数
if response.choices[0].message.tool_calls:      # 如果需要调用工具(工具不为空)
    result = response.choices[0].message.tool_calls[0]  # 获取第一个工具调用
    function_name = result.function.name    # 获取工具名称
    function_args = result.function.arguments  # 获取工具参数
    function_id = result.id  # 获取工具调用ID
    model_infer = response.choices[0].message.model_dump()  # 获取模型总的回复结果
    print('决策结果如下:')
    print('工具调用ID:',function_id)  # 输出工具调用ID
    print('调用工具:',function_name)  # 输出调用的工具名称
    print('工具参数:',function_args)  # 输出调用的工具参数
    print('模型推理结果:',model_infer)  # 输出模型推理结果
    messages.append(model_infer)  # 将模型回复添加到消息列表

# 三:执行(根据决策结果执行对应工具)
if function_name == 'screen_shot':   # 如果工具名称是截屏
    result = screen_shot(**json.loads(function_args))  # 调用截屏函数
if function_name == 'write_txt':   # 如果工具名称是写文本
    result = write_txt(**json.loads(function_args))  # 
message = {'role':'tool',
           'name':function_name,
           'content':result,
           'tool_call_id':function_id}  # 构建工具执行结果消息
messages.append(message)  # 将工具执行结果添加到消息列表


# 四:观察(将工具执行结果反馈给大模型)

response = client.chat.completions.create(
    model=model_name,   # 使用的模型名称
    messages=messages,  # 消息列表
)
result = response.choices[0].message.content  # 获取模型最终回复内容
print('最终回复:',result)  # 输出模型最终回复内容
message = {'role':'assistant','content':result}  # 构建模型最终回复消息
messages.append(message)  # 将模型最终回复消息添加到消息列表
print('完整消息列表:',messages)  # 输出完整消息列表
