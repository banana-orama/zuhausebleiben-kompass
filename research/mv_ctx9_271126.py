#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 9: welchem JSON-Pfad entstammen die 'fehlenden' CTA-Slugs?"""
import json

d = json.load(open("data/region-mecklenburg-vorpommern.json", encoding="utf-8"))
TARGETS = {"wohnumfeldverbesserung-beantragen", "treppenlift-foerderung-ohne-pflegegrad", "treppenlift-zuschuss"}


def walk(x, path=""):
    if isinstance(x, dict):
        for k, i in x.items():
            yield from walk(i, path + "." + k)
    elif isinstance(x, list):
        for j, i in enumerate(x):
            yield from walk(i, path + f"[{j}]")
    elif isinstance(x, str):
        yield path, x


for p, s in walk(d):
    if s in TARGETS:
        print(p, "=", s)
