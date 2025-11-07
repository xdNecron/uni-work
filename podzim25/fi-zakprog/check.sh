#!/usr/bin/bash

edulint check $0
mypy --strict $0
