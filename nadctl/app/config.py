controls = [
    ('Power', 'power_toggle'),
    ('Optical', 'source_OPT1'),
    ('Phono', 'source_PHONO'),
    ('Bluetooth', 'source_BT'),
    ('Bass EQ', 'basseq_toggle'),
    ('Mute', 'mute_toggle'),
]


nad_status = [
    ('Power', 'status_power'),
    ('Volume', 'status_volume'),
    ('Source', 'status_source'),
    ('Bass EQ', 'status_basseq'),
    ('Mute', 'status_mute'),
]

nad_status_label = [i[0] for i in nad_status]

nad_uri = 'http://nad.jumbogram.org'
nad_port = 8123

fade_steps = 5

