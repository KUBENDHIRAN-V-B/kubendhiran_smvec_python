# Take total seconds as input and convert them into hours, minutes and seconds using // and %
total_s = int(input("enter: "))
hours = total_s // 3600
rem_s = total_s % 3600
minutes = rem_s // 60
seconds = rem_s % 60
print(hours, minutes, seconds, sep=" : ")

