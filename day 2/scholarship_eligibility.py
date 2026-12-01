mark = int(input("enter your mark: "))
medal_input = input("Do you have sports medal? (yes/no): ")
medal = medal_input.strip().lower() == "yes"
cutoff = mark >= 90
eligible = medal or cutoff
print("marks eligibility   :", cutoff)
print("medal eligibility   :", medal)
print("Scholarship eligible:", eligible)

