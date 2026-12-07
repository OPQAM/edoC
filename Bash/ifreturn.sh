#!/bin/bash

existance_checker() {
    if [ -f "$1" ]; then
        return 0
    else
        return 33
    fi
}

if existance_checker "readme.md"; then
    echo "Readme file exists." 
else
    echo "Readme file does not exist."
fi
