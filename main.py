#setting
import logging
import datetime
n = 1
nn = n 
o = 0
list = []
i = int(input())

#process
while True:
  if n == i + 1:
    break

  if nn != 1 and nn/2 == nn//2:
    nn = nn/2
    o += 1
  elif nn != 1 and nn/2 != nn//2:
    nn = nn * 3 + 1
    o += 1
  
  if nn == n:
    list.append({"number": n, "worktimes": o, "state": "successful"})
    o = 0
    n += 1
    nn = n
  elif nn == 1:
    list.append({"number": n, "worktimes": o, "state": "failed"})
    o = 0
    n += 1
    nn = n

#result
logging.basicConfig(filename="log.log", level=logging.INFO, format="%(message)s")
nlist = []
date = datetime.date.today()
time = datetime.datetime.now().strftime("%H:%M:%S")
print("--------------------------")
logging.info("--------------------------")

print(f"[{date}] [{time}]")
logging.info(f"[{date}] [{time}]")

print("range of number: ")
logging.info("range of number: ")
print(f"{{1 -> {i}}}")
logging.info(f"{{1 -> {i}}}")

print("successfully established own loop number: ")
logging.info("successfully established own loop number: ")
for item in list:
  if item["state"] == "successful":
    print(item)
    logging.info(item)
  nlist.append(item["worktimes"])

print("maximum number of operations: ")
logging.info("maximum number of operations: ")
for item in list:
  if item["worktimes"] == max(nlist):
    print(item)
    logging.info(item)

print("--------------------------------------------------------")
logging.info("--------------------------------------------------------")

input()
