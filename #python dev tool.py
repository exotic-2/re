#python dev tool
choice = input("What do you want to do? (1: bash command automation 2:ssh automation 3:manage apache or sql 4:logs 5:exit) ")
if choice == "1":
    command = input("Enter the bash command you want to automate (ls pwd mkdir mv cd cp echo rm cat or touch): ")
    times = int(input("How many times do you want to run the command? "))
    for i in range(times):
        if command == "ls":
            import subprocess
            subprocess.run(["ls"])
        elif command == "pwd":
            import subprocess
            subprocess.run(["pwd"])
        elif command == "mkdir":
            dir_name = input("Enter the directory name: ")
            import subprocess
            subprocess.run(["mkdir", dir_name])
        elif command == "mv":
            src = input("Enter the source file/directory: ")
            dst = input("Enter the destination file/directory: ")
            import subprocess
            subprocess.run(["mv", src, dst])
        elif command == "cd":
            dir_name = input("Enter the directory name: ")
            import os
            os.chdir(dir_name)
        elif command == "cp":
            src = input("Enter the source file/directory: ")
            dst = input("Enter the destination file/directory: ")
            import subprocess
            subprocess.run(["cp", src, dst])
        elif command == "echo":
            text = input("Enter the text to echo: ")
            import subprocess
            subprocess.run(["echo", text])
        elif command == "rm":
            target = input("Enter the file/directory to remove: ")
            import subprocess
            subprocess.run(["rm", target])
        elif command == "cat":
            file_name = input("Enter the file name: ")
            import subprocess
            subprocess.run(["cat", file_name])
        elif command == "touch":
            file_name = input("Enter the file name: ")
            import subprocess
            subprocess.run(["touch", file_name])
        else:            print("Invalid command. Please choose from ls, pwd, mkdir, mv, cd, cp, echo, rm, cat, or touch.")
elif choice == "2":
    ssh_command = input("Which ssh command do you want to automate? (1: ssh 2: scp 3: sftp) ")
    if ssh_command == "1":
        host = input("Enter the host address: ")
        name = input("Enter the username: ") 
        import subprocess
        subprocess.run(["ssh", f"{name}@{host}"])
    elif ssh_command == "2":
        src = input("Enter the source file/directory: ")
        dst = input("Enter the destination file/directory: ")
        import subprocess
        subprocess.run(["scp", src, dst])
    elif ssh_command == "3":        host = input("Enter the host address: ")
    name = input("Enter the username: ")
    subprocess.run(["sftp", f"{name}@{host}"])
   
elif choice == "3":
  #admin page finder





 print("Page key: main.py = database and server admin panel")
 admin_type = input("Which admin page:")
 if admin_type == "main.py":   print("Loading file")
import subprocess

def main():
    sql_apache = input("Do you want to manage apache or sql: ").strip().lower()
    if sql_apache == "apache":
        manage_apache()
    elif sql_apache == "sql":
        manage_sql()
    else:
        print("Invalid selection.")

def manage_apache():
    choice = input("Select apache command (start, stop, restart, reload): ").strip().lower()
    if choice in ["start", "stop", "restart", "reload"]:
        print(f"Executing {choice} on Apache...")
        result = subprocess.run(
            ['ssh', 'ro-bo-ai@192.168.86.45', f'sudo systemctl {choice} apache2'],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("Apache command executed successfully.")
        else:
            print(f"Error: {result.stderr}")
    else:
        print("Invalid selection.")

def manage_sql():
    choice = input("Select SQL command (start, stop, restart, dump, admin, import, check or open shell): ").strip().lower()
    
    if choice in ["start", "stop", "restart"]:
        print(f"Executing {choice} on SQL...")
        result = subprocess.run(
            ['ssh', 'ro-bo-ai@192.168.86.45', f'sudo systemctl {choice} mariadb'],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("SQL command executed successfully.")
        else:
            print(f"Error: {result.stderr}")
            
    elif choice == "dump":
        file_name = input("Enter the name of the file to save the dump (e.g., backup.sql): ")
        database_name = input("Enter the name of the database to dump: ")
        print(f"Dumping SQL database {database_name} on remote server...")
        remote_cmd = f"sudo mariadb-dump -u root {database_name} > {file_name}"
        
        result = subprocess.run(
            ['ssh', 'ro-bo-ai@192.168.86.45', 'bash', '-c', remote_cmd],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("SQL database dumped successfully.")
        else:
            print(f"Error: {result.stderr}")
            
    elif choice == "admin":
        print("Available options: reload, status, shutdown, version")
        admin_cmd = input("Enter the admin command/argument: ")
        result = subprocess.run(
            ['ssh', 'ro-bo-ai@192.168.86.45', f'sudo mariadb-admin {admin_cmd}'],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("Admin command executed successfully.")
        else:
            print(f"Error: {result.stderr}")
            
    elif choice == "import":
        file_path = input("Enter the path to the SQL file on the remote server to import: ")
        database_name = input("Enter the name of the database to import into: ")
        print(f"Importing SQL file {file_path} into database {database_name}...")
        
        # Using mariadb to import the file 
        remote_cmd = f"mariadb --user=root --password=mac {database_name} < {file_path}"
        result = subprocess.run(
            ['ssh', 'ro-bo-ai@192.168.86.45', 'bash', '-c', remote_cmd],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("SQL file imported successfully.")
        else:
            print(f"Error: {result.stderr}")
            
    elif choice == "check":
        type_check = input("Do you want to check 'all' databases or a 'specific' database?: ").strip().lower()
        
        if type_check == "all":
            result = subprocess.run(
                ['ssh', 'ro-bo-ai@192.168.86.45', 'sudo mariadb-check -u root -p --all-databases'],
                capture_output=True, text=True
            )
        elif type_check == "specific":
            database_check_name = input("Enter the name of the database to check: ")
            result = subprocess.run(
                ['ssh', 'ro-bo-ai@192.168.86.45', f'sudo mariadb-check -u root -p {database_check_name}'],
                capture_output=True, text=True
            )
        else:
            print("Invalid check selection.")
            return

        if result.returncode == 0:
            print("SQL status checked successfully.")
            if choice == "open shell":
                subprocess.run(['ssh', 'ro-bo-ai@192.168.86.45', 'sudo mariadb'])
        else:
            print(f"Error: {result.stderr}")
    else:
        print("Invalid SQL command selection.")

if __name__ == "__main__":
    main()

else:
    print("Wrong password")
  
