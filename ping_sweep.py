import subprocess

network = input("Enter Network Address : eg -->> 0.0.0")

try:

    for i in range(1,255):

        ip_add = f"{network}.{i}"

        ping = subprocess.run(["ping", "-c","1","ip_add"],capture_output=True)

        if ping.returncode == 0:

            print(f"{ip_add} is alive")

except Exception as error:

        print(f"Error : {error}")


