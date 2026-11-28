import random
spin=[]
def spin_cylinder():
  for i in range(1,7):
    for n in spin:
      number=randint(1,6)
      if number==n:
        while number==n:
          number=randint(1,6)
          spin.append(number)
      else:
        spin.append(number)

print(spin)
