# Aplikasi game secret number

secret_number = 777
guess_number = int(input("Masukan Tebak Angkat:"))

while guess_number != secret_number:
    print("Tebakan salah, Silahkan coba lagi")
    print("anda terjebak dalam perputaran abadi")
    guess_number = int(input("masukan tebak angka:"))

print("selamat.. !!, tebakan anda benar!!")
print("kode ini saya buat di codespace")