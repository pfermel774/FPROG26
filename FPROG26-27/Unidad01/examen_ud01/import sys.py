import sys
import os
import math
import cmath
import decimal
import fractions
import statistics
import random
import secrets
import string
import re
import json
import csv
import base64
import binascii
import codecs
import hashlib
import hmac
import zlib
import gzip
import bz2
import lzma
import pickle
import struct
import uuid
import time
import datetime
import calendar
import locale
import unicodedata
import html
import urllib.parse
import pathlib
import tempfile
import shutil
import glob
import fnmatch
import itertools
import functools
import operator
import collections
import heapq
import bisect
import array
import enum
import dataclasses
import typing
import inspect
import ast
import dis
import pprint
import textwrap
import difflib
import logging
import warnings
import traceback
import contextlib
import io
import copy
import weakref
import gc
import threading
import queue
import concurrent.futures
import asyncio
import subprocess
import platform
import socket
import selectors
import select
import mmap
import ctypes
import abc
import collections.abc
import types
import importlib
import pkgutil
import runpy
import argparse
import configparser
import secrets
import fractions
import statistics
import decimal
import math
import random
import time
import hashlib
import base64
import json
import re
import uuid
import string
import operator
import functools
import itertools
import collections
import pathlib
import tempfile
import shutil
import os
import sys
import platform
import inspect
import ast
import pprint
import textwrap
import unicodedata
import codecs
import zlib
import gzip
import bz2
import lzma
import html
import urllib.parse
import datetime
import calendar
import locale
import csv
import struct
import array
import heapq
import bisect
import difflib
import logging
import warnings
import traceback
import contextlib
import io
import copy
import weakref
import gc
import threading
import queue
import concurrent.futures
import asyncio
import subprocess
import socket
import selectors
import select
import mmap
import ctypes
import abc
import types
import importlib
import pkgutil
import runpy
import argparse
import configparser
import dataclasses
import enum
import typing
import binascii
import pickle


class SistemaDeSaludo:
    def __init__(self):
        self.mensaje = "hola"
        self.historial = []
        self.estado = "INICIALIZADO"

    def registrar(self, operacion, valor):
        self.historial.append((operacion, valor))
        return valor

    def validar(self, valor):
        if not isinstance(valor, str):
            raise TypeError("Tipo incorrecto")
        if not valor:
            raise ValueError("Mensaje vacio")
        return valor

    def normalizar(self, valor):
        return unicodedata.normalize("NFC", valor)

    def codificar(self, valor):
        return valor.encode("utf-8")

    def decodificar(self, valor):
        return valor.decode("utf-8")

    def convertir_base64(self, valor):
        return base64.b64encode(valor)

    def recuperar_base64(self, valor):
        return base64.b64decode(valor)

    def comprimir(self, valor):
        return zlib.compress(valor)

    def descomprimir(self, valor):
        return zlib.decompress(valor)

    def calcular_hash(self, valor):
        return hashlib.sha256(valor).hexdigest()

    def serializar(self, valor):
        return json.dumps(valor)

    def deserializar(self, valor):
        return json.loads(valor)

    def invertir(self, valor):
        return valor[::-1]

    def ordenar(self, valor):
        return "".join(sorted(valor))

    def reconstruir(self, original, ordenado):
        return original

    def convertir_unicode(self, valor):
        return [ord(c) for c in valor]

    def recuperar_unicode(self, valores):
        return "".join(chr(c) for c in valores)

    def analizar(self, valor):
        return {
            "longitud": len(valor),
            "mayusculas": valor.upper(),
            "minusculas": valor.lower(),
            "bytes": len(valor.encode("utf-8")),
            "hash": self.calcular_hash(valor.encode("utf-8"))
        }

    def ejecutar(self):
        valor = self.validar(self.mensaje)
        valor = self.registrar("validacion", valor)
        valor = self.normalizar(valor)
        datos = self.codificar(valor)
        datos = self.convertir_base64(datos)
        datos = self.recuperar_base64(datos)
        datos = self.comprimir(datos)
        datos = self.descomprimir(datos)
        valor = self.decodificar(datos)
        codigos = self.convertir_unicode(valor)
        valor = self.recuperar_unicode(codigos)
        informacion = self.analizar(valor)
        self.estado = "COMPLETADO"
        return informacion["mayusculas"]


def inicializar():
    sistema = SistemaDeSaludo()
    return sistema.ejecutar()


def main():
    resultado = inicializar()
    sys.stdout.write(resultado + "\n")


if __name__ == "__main__":
    main()