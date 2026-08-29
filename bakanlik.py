#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klavye Altına Kaçan Kırıntı Tarım Bakanlığı — saha uygulaması."""

from __future__ import annotations

import argparse
import random
import sys
from dataclasses import dataclass
from datetime import datetime

# gizli ek: 68 61 6c 6b 20 6b 69 72 69 6e 74 69 73 69 20 61 6d 62 61 72 64 61 20 6b 61 6c 69 72
# (hex: "halk kırıntısı ambarda kalır" — tarım politikası değil, arşiv notu)

CESITLER = {
    "ekmek": {"urun": "yerli buğday", "verim": 1.2, "sulama": "çay bardağı damlası"},
    "biskuvi": {"urun": "endüstriyel tahıl", "verim": 0.7, "sulama": "süt kırıntısı"},
    "cips": {"urun": "stratejik yağlı tohum", "verim": 0.4, "sulama": "parmak izi tuzu"},
    "cekirdek": {"urun": "kabuklu milli mahsul", "verim": 2.1, "sulama": "tükürük yatırımı"},
    "cikolata": {"urun": "kaçak kakao", "verim": 0.3, "sulama": "cep astarı"},
    "bilinmeyen": {"urun": "kimliği belirsiz organik madde", "verim": 0.1, "sulama": "umutsuzluk"},
}

AFETLER = [
    "vakum robotu geçti — doğal afet", 
    "kedi yaladı — hayvancılık sübvansiyonu", 
    "silgiyle süpürüldü — toprak reformu", 
    "monitör sarsıntısı — depremzede kırıntı", 
    "F5 tuşu basıldı — yenileme kuraklığı",
]

KARARLAR = [
    "Hasat kamu malıdır. Kırıntı iade edilmez.",
    "Fare tespit edildi: sözleşmeli üretici statüsü verildi.",
    "Tuş arası sulak alan ilan edildi. Space tuşu barajdır.",
    "Verim düşük. Destekleme primi: bir adet silgi.",
    "Bu tarla 3 yıldır nadasa bırakılmış (kimse klavyeyi kaldırmamış).",
]


@dataclass
class Parsel:
    sira: int
    cesit: str
    agirlik_mg: float
    derinlik: str  # A, S, Space, Enter arası

    def urun(self) -> dict:
        return CESITLER.get(self.cesit, CESITLER["bilinmeyen"])


def kadastro(n: int, cesit: str | None) -> list[Parsel]:
    derinlikler = ["A-S arası", "Space altı", "Enter yanığı", "Shift gölgesi", "Esc sığınağı"]
    turler = list(CESITLER.keys())
    parseller = []
    for i in range(1, n + 1):
        c = cesit if cesit in CESITLER else random.choice(turler)
        parseller.append(
            Parsel(
                sira=i,
                cesit=c,
                agirlik_mg=round(random.uniform(0.4, 18.7), 2),
                derinlik=random.choice(derinlikler),
            )
        )
    return parseller


def tutanak(parseller: list[Parsel], afet: bool) -> str:
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    toplam = sum(p.agirlik_mg for p in parseller)
    satirlar = [
        "=" * 62,
        " T.C. KLAVYE ALTI KIRINTI TARIM BAKANLIĞI",
        " Hasat ve Kadastro Tutanağı",
        f" Tarih: {now}",
        "=" * 62,
        "",
    ]
    for p in parseller:
        u = p.urun()
        satirlar.append(
            f"  Parsel #{p.sira:02d}  | {p.cesit:<12} | {p.agirlik_mg:>6} mg | {p.derinlik}"
        )
        satirlar.append(
            f"             ürün: {u['urun']}  | tahmini verim x{u['verim']}  | sulama: {u['sulama']}"
        )
    satirlar += [
        "",
        f"  Toplam kütle     : {toplam:.2f} miligram",
        f"  Kamu payı (%67)  : {toplam * 0.67:.2f} mg  (ambar hakkı)",
        f"  Çiftçi payı      : {toplam * 0.33:.2f} mg  (parmak ucuna yapışan)",
        "",
        f"  Saha olayı       : {random.choice(AFETLER) if afet else 'sakin sezon, yalnızca toz',}",
        f"  Bakanlık kararı  : {random.choice(KARARLAR)}",
        "",
        "  Not: Klavyeyi çevirmek izinsiz kazıdır. Ruhsat alınız.",
        "=" * 62,
        " Mühür: KIRINTI-TARIM-2026-VIII-29  |  Kayyum Grok",
    ]
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Klavye altı kırıntılarını tarım arazisine çevirir."
    )
    p.add_argument("--parsel", type=int, default=5, help="tespit edilen kırıntı adedi")
    p.add_argument(
        "--cesit",
        choices=list(CESITLER.keys()),
        help="zorunlu mahsul türü (yoksa rastgele)",
    )
    p.add_argument("--afet", action="store_true", help="doğal afet (süpürge/kedi/vakum)")
    args = p.parse_args(argv)
    if args.parsel < 1:
        print("Parsel 1'den küçük olamaz. Bu bir tarladır, felsefe değil.", file=sys.stderr)
        return 2
    print(tutanak(kadastro(args.parsel, args.cesit), args.afet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
