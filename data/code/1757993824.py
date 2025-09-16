def compare_numbers():
    """
    比较三个数字的大小，输出最大值和最小值
    """
    try:
        # 获取用户输入的三个数字
        num1 = float(input("请输入第一个数字: "))
        num2 = float(input("请输入第二个数字: "))
        num3 = float(input("请输入第三个数字: "))
        
        # 比较三个数字的大小
        max_num = max(num1, num2, num3)
        min_num = min(num1, num2, num3)
        
        # 输出结果
        print(f"最大值是: {max_num}")
        print(f"最小值是: {min_num}")
        
    except ValueError:
        # 处理输入非数字的情况
        print("错误：请输入有效的数字！")
    except Exception as e:
        # 处理其他可能的异常
        print(f"发生错误: {e}")

# 调用函数
if __name__ == "__main__":
    compare_numbers()