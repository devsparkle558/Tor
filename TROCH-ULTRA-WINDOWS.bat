@echo off
echo TROCH ULTRA – מוריד ומפעיל TOR עם גשרים...
curl -L -o tor.zip https://archive.torproject.org/tor-package-archive/torbrowser/15.0.2/tor-expert-bundle-windows-x86_64-15.0.2.tar.gz
tar -xf tor.zip
cd tor-*
echo SocksPort 9050 > torrc
echo UseBridges 1 >> torrc
echo ClientTransportPlugin obfs4 exec obfs4proxy.exe >> torrc
echo ClientTransportPlugin snowflake exec snowflake-client.exe >> torrc
echo Bridge snowflake 192.0.2.2:80 >> torrc
start tor.exe -f torrc
echo TOR פועל על 9050 עם Snowflake!