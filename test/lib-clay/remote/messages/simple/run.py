from subprocess import Popen, PIPE
from sys import argv

server = Popen([argv[1], "server"], stdin=PIPE, stderr=PIPE, text=True)
client = Popen([argv[1], "client", "zim", "zang", "zung"], stdout=server.stdin, stderr=PIPE, text=True)

servererr = server.communicate()[1]
clienterr = client.communicate()[1]

print("-- server stderr")
print(servererr, end="")
print("-- client stderr")
print(clienterr, end="" if clienterr.endswith("\n") else "\n")
