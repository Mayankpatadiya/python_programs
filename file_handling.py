import os
status= False
File=input("Enter File name (.txt):-")

if os.path.exists(File):
            status = True
            print("File Exists !")
            print("\n 1- Read File \n 2- Write contant \n 3- Delete File \n 4- Exit")
            user = int(input("Enter Your choice (option 1 to 5):"))
            match user:
                  case 1:
                        with open(File,'r') as file:
                              contant = file.read()
                              print(contant)
                  case 2:
                        Enter_cont = input("Enter File contant: -")
                        with open(File,'w') as file:
                              contant = file.write(Enter_cont)
                  case 3:
                  
                        os.remove(File)
                        print("File deleted successfully!")
                  case 4:
                        exit(0)
                  case _:
                        print("Invalid choice!")
else:
      print("File Not Found")
      new = input("Do You Want to create new file (yes/no): -")
      if new == 'yes':
            new_file= input("Enter file name (.txt) : -")
            with open(new_file, "w") as file:
                  pass
            print("New file {new_file} is created sucessfully!!!")
      else:
             print("Error")
