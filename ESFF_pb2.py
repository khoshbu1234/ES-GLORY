# -*- coding: utf-8 -*-
"""Alias / compatibility module for ESFF_pb2 (maps to thunderFF_pb2 StartMatch etc)."""
try:
    from thunderFF_pb2 import *
except Exception:
    pass

# Minimal stubs so imports never crash if thunderFF missing fields
class _Stub:
    def ParseFromString(self, *a, **k): return None
    def SerializeToString(self): return b""

class StartMatch(_Stub):
    def __init__(self):
        self.main = type("M", (), {"region_list": [], "client_version": type("C", (), {"remote_version": ""})()})()
