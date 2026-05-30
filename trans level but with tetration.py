trans_level = float(0)
trans_before = ""
beat = ""
hours = 0
one_hundred = ""

trans = input("Are you trans?(yes/no): ").lower()
played = input("Have you played Celeste?(yes/no) ").lower()

if trans == "yes":
    trans_level += 1.0

if (played == "yes") and (trans == "yes"):
    trans_level += 1.0

if (trans == "yes") and (played == "yes"):
    trans_before = input("Were you trans before playing Celeste?(yes/no) ").lower()

if (trans == "yes") and (played == "yes"):
    beat = input("Have you beat Celeste?(yes/no) ").lower()

if (beat == "yes") and (trans == "yes"):
    trans_level += 20.0
elif (beat == "yes") and (trans != "yes"):
    trans_level += 1.0

if (played == "yes") and (trans == "yes"):
    hours = (float(input("How many hours do you have on Celeste?")))

trans_level += hours*0.1

if (played == "yes") and (trans == "yes") and (beat == "yes"):
    one_hundred = input("Have you 100 percented Celeste?").lower()

if one_hundred == "yes":
    trans_level += 100.0

if trans_before == "yes":
    trans_level = trans_level**(trans_level**trans_level)

print("trans level = " + (str(trans_level)))
