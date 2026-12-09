amt=int(input("Enter balannce amt:"))
count_100=amt//100
rem_100=amt%100

count_50=rem_100//50
rem_50=rem_100%50

count_20=rem_50//20
rem_20=rem_50%20

count_10=rem_20//10
rem_10=rem_20%10

count_5=rem_10//5
rem_5=rem_10%5

count_2=rem_5//2
rem_2=rem_5%2

count_1=rem_2//1
rem_1=rem_2%1
total=count_100+count_50+count_20+count_10+count_5+count_2+count_1
print("Min number:",total)
