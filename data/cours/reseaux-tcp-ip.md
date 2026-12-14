# Réseaux : le modèle TCP/IP

## Les couches du modèle TCP/IP
Le modèle TCP/IP organise les communications réseau en quatre couches : la couche accès réseau, la couche Internet, la couche transport et la couche application. Chaque couche rend un service à la couche supérieure et s'appuie sur la couche inférieure. Le modèle OSI, plus théorique, compte sept couches.

## Adressage IPv4 et masque de sous-réseau
Une adresse IPv4 est codée sur 32 bits et s'écrit en notation décimale pointée, par exemple 192.168.1.10. Le masque de sous-réseau indique quelle partie de l'adresse désigne le réseau et quelle partie désigne l'hôte. En notation CIDR, 192.168.1.0/24 signifie que les 24 premiers bits identifient le réseau, ce qui laisse 254 adresses utilisables pour les hôtes. L'adresse IPv6 est codée sur 128 bits.

## TCP et UDP
TCP est un protocole de transport orienté connexion : il établit une session par une poignée de main en trois temps (SYN, SYN-ACK, ACK), garantit l'ordre des segments et retransmet les segments perdus. UDP est un protocole sans connexion, plus léger, qui ne garantit ni l'ordre ni la livraison. UDP convient à la voix sur IP, à la vidéo en direct et au DNS.

## Les ports
Un port est un numéro sur 16 bits qui identifie une application sur un hôte. Le port 80 est utilisé par HTTP, le port 443 par HTTPS, le port 22 par SSH et le port 53 par DNS. Le couple adresse IP et port forme un socket.

## Le DNS
Le DNS (Domain Name System) traduit un nom de domaine, comme www.exemple.fr, en adresse IP. La résolution interroge successivement les serveurs racine, les serveurs du domaine de premier niveau puis le serveur faisant autorité pour le domaine.
