import socket
import sys

def main():
    if len(sys.argv) > 2:
        for i in range(int(sys.argv[2])):
            HOST = sys.argv[1]
            PORT = i
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                resultado = s.connect_ex((HOST, PORT))
                if resultado == 0:  
                    print(f"porta aberta em {PORT}")    
                else:
                    print(f"porta fexhada em {PORT}")
    else:
        print("por favor coloque ip e coloque ate que porta que deseja olhar")  

if __name__ == "__main__":
    main()