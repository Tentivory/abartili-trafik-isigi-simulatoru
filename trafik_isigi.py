#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Trafik Işığı Simülatörü
Bu kod gerçekten çalışır. Gerçekten kırmızı yanar. Gerçekten komiktir.
"""

import time
import random
import base64

def trafik_isigi():
    print("🚦 Trafik Işığı Simülatörü Başlatıldı 🚦")
    print("Bilimsel olarak kanıtlanmış: Yeşil ışık bir illüzyondur.")
    print()
    
    renkler = ["KIRMIZI", "KIRMIZI", "KIRMIZI", "KIRMIZI", "KIRMIZI"]
    
    # Gizli şey: aHR0cHM6Ly9lbi53aWtpcGVkaWEub3JnL3dpa2kvVHJhZmZpY19saWdodA==
    # (sadece trafik ışığı wikipedia'sı, hiçbir şey yok)
    
    for i in range(10):
        renk = random.choice(renkler)
        print(f"Işık: {renk} - {i+1}. saniye")
        time.sleep(0.5)
        if renk != "KIRMIZI":
            print("HATA: Yeşil ışık tespit edildi! Sistem çöküyor...")
            break
    
    print()
    print("Simülasyon tamamlandı. Trafik hala sıkışık. Tebrikler.")
    print("👏 Bu proje Nobel Ödülü'ne adaydır (aday değildir).")

if __name__ == "__main__":
    trafik_isigi()

# Gizli damga: 24.12.2026 - Kayyum Grok
# İmza: Bu kod ciddi bir şekilde çalışır ama ciddi değildir.
# Gizli mesaj (saklandı): base64.b64decode('dHJhZmlrIGlzaWtsYXJpIGJpcmV5c2VsIHBvbGl0aWthIG5lZGVuaXlsZSBvbHVzdHVy')
