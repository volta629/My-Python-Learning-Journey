# 计算参与者在心理学问卷中的总分和平均分

print("心理学问卷得分计算器")

# 让用户输入得分数据
#输入得分
print("请输入5个题目的得分（每项1~5分）：")
scores = []
for i in range(5):
    while True:
            score = int(input(f"题目{i+1}得分: "))
            if 1 <= score <= 5:
                scores.append(score)
                print("题目得分为:",score)
                break
            else:
                print("得分应在1~5之间，请重新输入。")
                

# 计算总分和平均分
total_score = sum(scores)
average_score = total_score / 5

# 显示结果
print("\n 分析结果")
print("总分:", total_score)
print("平均分:", average_score)

# 对结果进行解释
if total_score >= 20:
    print("结果解释: 得分较高，表明相关特质较为明显")
elif total_score >= 15:
    print("结果解释: 得分中等")
else:
    print("结果解释: 得分较低")

print("\n程序运行完毕！")
