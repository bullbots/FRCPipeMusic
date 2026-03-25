@echo off
echo Building FRCPipeMusic...
pyinstaller --onefile --noconsole --add-data "mario_pipe.wav;." --add-binary "C:\Users\warre\AppData\Local\Programs\Python\Python313\Lib\site-packages\native\ntcore\lib\ntcore.dll;." --add-binary "C:\Users\warre\AppData\Local\Programs\Python\Python313\Lib\site-packages\native\wpinet\lib\wpinet.dll;." --add-binary "C:\Users\warre\AppData\Local\Programs\Python\Python313\Lib\site-packages\native\wpiutil\lib\wpiutil.dll;." --name FRCPipeMusic frc_pipe_music.py --noconfirm
echo.
echo Done! Executable is in the dist\ folder.
pause
