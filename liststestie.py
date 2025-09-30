import time

R1_ip_address = "192.168.1.1"
R2_ip_address = "192.168.1.2"
R3_ip_address = "192.168.1.3",

router_ip_addresses = ["192.168.1.1", "192.168.1.2", "192.168.1.3"] [1, 2, 3, 4, 5, 6 , 7 , 8 , 8 , 9 , 10]

print ("Avaiable router IPs is as follows:")
print (router_ip_addresses)

print ("R1, R2, R3 would equal to the following (in that order)")
print (router_ip_addresses[0])
print (router_ip_addresses[1])
print (router_ip_addresses[2])

time.sleep (3)

router_ip_addresses.append("192.168.1.189")
print ("Newcomer connecting, listing connected IP-addresses again.")
print (router_ip_addresses)


time.sleep(3)


router_ip_addresses.pop("192.168.1.189")
print ("User disconnect at 7 Ghz.")
print(router_ip_addresses)
