users =  {
	"admin": "123" }
def login(username,pasword):
	if username in users:
		if users[username] == pasword:
			return "login berhasil"
		else:
			return "pasword salah"
	else:
		return "username tidak di temukan"

while True:
	print("=== menu ===")
	print("1. login")
	print("2. menu")

	pilih = input("pilih: ")
	if pilih == "1":
		user = input("username: ")
		pw = input("pasword: ")
		print(login(user , pw))

	elif pilih == "2":
		break
