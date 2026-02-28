import os
import time

# Renk Ayarları
KIRMIZI = '\033[1;31m'
YESIL = '\033[1;32m'
MAVI = '\033[1;34m'
BEYAZ = '\033[1;37m'
NORMAL = '\033[0m'

def deniz_banner():
    os.system('clear')
    # Her yerde Deniz yazan o büyük banner
    print(KIRMIZI + """
    ##########################################################
    #                                                        #
    #   DDDDD   EEEEEEE  NN   NN  IIIIIII  ZZZZZZZ           #
    #   DD  DD  EE       NNN  NN    III       ZZZ            #
    #   DD   DD EEEEE    NN N NN    III      ZZZ             #
    #   DD   DD EE       NN  NNN    III     ZZZ              #
    #   DDDDDD  EEEEEEE  NN   NN  IIIIIII  ZZZZZZZ           #
    #                                                        #
    #            --- DENIZ HACKING INTERFACE ---             #
    #              Property of: DENIZ OS v1.0                #
    ##########################################################
    """ + NORMAL)
    
    print(MAVI + """
             (                      )
            |\    _,,,---,,_      /|
     Deniz  /,`.-'`'    -.  ;-;;,_  |,  Deniz
           |,4-  ) )-,_..;\ (  `'-'
          '---''(_/--'  `-'\_)      Dragon of Deniz
    """ + NORMAL)

def deniz_menu():
    deniz_banner()
    print(BEYAZ + " [1] DENIZ - SMS Bombardımanı (TBomb)")
    print(" [2] DENIZ - Phishing Portalı")
    print(" [3] DENIZ - Hedef IP Tarama")
    print(" [4] DENIZ - Sistem Bilgilerini Göster")
    print(KIRMIZI + " [X] DENIZ - Sistemden Güvenli Çıkış" + NORMAL)
    print("\n" + YESIL + "----------------------------------------------------------" + NORMAL)

def main():
    while True:
        deniz_menu()
        secim = input(BEYAZ + " Deniz@Kali:~# " + NORMAL)

        if secim == "1":
            print(YESIL + "\n[+] Deniz SMS Modülü Başlatılıyor...")
            time.sleep(2)
        elif secim == "2":
            print(YESIL + "\n[+] Deniz Phishing Modülü Hazırlanıyor...")
            time.sleep(2)
        elif secim == "X" or secim == "x":
            print(KIRMIZI + "\n[!] Deniz sistemi kapatıyor... Güle güle!")
            break
        else:
            print(KIRMIZI + "\n[!] Deniz: Hatalı seçim yaptın, tekrar dene.")
            time.sleep(1.5)

if __name__ == "__main__":
    main()
