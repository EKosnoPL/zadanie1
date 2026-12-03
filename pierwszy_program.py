uzytkownik = "ewa"
host = "lab01"
adres = "192.0.2.27"
data = "Nov 23"
godzina = "14:37:08"

print(f"{data} {godzina} {host} sshd: Failed password for {uzytkownik} from {adres}")
print(f"O godzinie {godzina} odnotowano nieudaną próbę logowania SSH użytkownika "
      f"{uzytkownik} na hoście {host} z adresu IP {adres}.")