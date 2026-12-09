SRC_PATH="..\\player"
SRC="mg.asm"
wine avrasm2.exe "$SRC_PATH\\$SRC" -I $SRC_PATH -I include -fI
