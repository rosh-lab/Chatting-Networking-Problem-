#Program which will establish a chatting between two devices.
#ServerChat.py
import socket
s=socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("127.0.0.1",8558))
s.listen(2)
while True:
    cs,ca=s.accept()
    csdata=cs.recv(1024).decode()
    print("Student---->{}".format(csdata))
    sdata=input("KVR--->")
    cs.send(sdata.encode())