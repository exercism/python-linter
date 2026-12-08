# checks: global-variable-not-assigned
"""`global` statements for names that the function never assigns."""
import random

COUNT = 0
NAMES = []


def increment():
    global COUNT
    COUNT += 1
    return COUNT


def add_name(name):
    global NAMES  # [global-variable-not-assigned]
    NAMES.append(name)


def reseed():
    global random
    random = None


def show():
    global COUNT, NAMES  # [global-variable-not-assigned, global-variable-not-assigned]
    print(COUNT, NAMES)


def reset():
    global NAMES
    del NAMES
