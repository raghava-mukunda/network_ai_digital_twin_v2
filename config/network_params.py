HEADER_BYTES = 58

TRAFFIC_CLASSES = {

    "VoIP": {

        "priority": 3,

        "weight": 5

    },

    "Video": {

        "priority": 2,

        "weight": 3

    },

    "FTP": {

        "priority": 1,

        "weight": 1

    }

}


TCP_PORTS = {

    20: "FTP",

    21: "FTP",

    22: "SSH",

    23: "TELNET",

    25: "SMTP",

    53: "DNS",

    80: "HTTP",

    110: "POP3",

    143: "IMAP",

    443: "HTTPS"

}


UDP_PORTS = {

    53: "DNS",

    67: "DHCP",

    68: "DHCP",

    69: "TFTP",

    123: "NTP",

    161: "SNMP",

    5004: "VoIP",

    5060: "VoIP",

    5061: "VoIP"

}


VIDEO_PORTS = [

    1935,

    554,

    8080,

    8554

]


DEFAULT_BANDWIDTH = 100e6

DEFAULT_DISTANCE = 1000

DEFAULT_PROPAGATION_SPEED = 2e8

DEFAULT_BER = 1e-9

DEFAULT_PROCESSING_DELAY = 100e-6

WINDOW_SIZE = 1.0