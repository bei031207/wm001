from langchain_core.tools import tool
from openai import OpenAI
import time
import os


@tool
def ask_fruit_price(fruit):

    '''
    询问水果价格
    :param fruit: 水果名称
    :return: 水果价格
    '''

    if 'pingguo' in fruit or '苹果' in fruit:
        return '苹果的价格是5元/kg'
    elif 'xiangjiao' in fruit or '香蕉' in fruit:
        return '香蕉的价格是4元/kg'
    elif 'putao' in fruit or '葡萄' in fruit:
        return '葡萄的价格是6元/kg'
    else:
        return '其他水果价格为10元/kg'


@tool 
def calculate(expression):
    '''
    计算数学表达式
    :param expression: 数学表达式
    :return: 计算结果
    '''
    result = eval(expression)
    return str(result)


@tool
def write_python(request):
    '''
    编写python代码
    :param request: 需求描述
    :return: python代码
    '''
    url = 'https://api.deepseek.com'
    api_key = 'sk-9cc79d17dec3438e92ef90db423e20c1'
    model_name = 'deepseek-chat'
    client = OpenAI(api_key=api_key, base_url=url)
    prompt = '''
    你是一个编程专家，能够根据用户的需求编写python代码。
    请根据用户的需求编写python代码。
    你的输出有且仅有python代码，不要输出其他内容。
    用户的需求如下：
    '''
    query = prompt + request
    message = {'role':'user','content':query}   # 用户消息
    messages = [message]    # 将用户消息添加到消息列表
    response = client.chat.completions.create(
        model=model_name,   # 使用的模型名称
        messages=messages,  # 消息列表
    )
    result = response.choices[0].message.content  # 获取模型最终回复内容
    return result


@tool
def write_code(code):
    '''
    保存用户编写的代码
    :param code: 用户编写的代码
    :return: 保存路径
    '''
    save_path = '../data/code/'
    time_path = str(int(time.time()))
    path = save_path + time_path + '.py'
    if not os.path.exists(save_path):
        os.makedirs(save_path)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(code)
    return '代码已保存到' + path


@tool
def running_python(path):
    '''
    运行python代码
    :param path: 代码路径
    :return: 运行结果
    '''
    try:
        if not os.path.exists(path):
            return '代码文件不存在'
        # 使用exec运行代码，并捕获输出
        with open(path, 'r', encoding='utf-8') as f:
            code = f.read()
        local_vars = {}
        exec(code, {}, local_vars)
        return '代码运行成功，结果为：' + str(local_vars)
    except Exception as e:
        return '代码运行出错：' + str(e)

if __name__ == '__main__':
    #result = ask_fruit_price('苹果')
    #result = write_python('计算两个数的和')
    result = write_code('print("Hello, World!")')
    #result = running_python('../data/code/1757993824.py')
    print(result)