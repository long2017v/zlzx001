#配合提示信息输入本队和三个对手球队的实力，保存在a,b,c,d四个变量中
a = int(input("请输入本队实力："))
b = int(input("请输入对手一实力："))
c = int(input("请输入对手二实力："))
d = int(input("请输入对手三实力："))

avsb = (a>b)*3 + (a == b) #本队和对手一的积分
avsc = (a>c)*3 + (a == c) #本队和对手二的积分
avsd = (a>d)*3 + (a == d) #本队和对手三的积
print("本队和对手一的积分是：",avsb)
print("本队和对手二的积分是：",avsc)
print("本队和对手三的积分是：",avsd)
score = avsb + avsc + avsd#本队总积分
print("小组赛球队可以得到的总积分是：",score)