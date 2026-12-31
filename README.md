# AW-Libre

An open source alternative to Alienware Command Center (AWCC) for Linux desktops.

The app is built with GTK 4 and libadwaita (Adw), using the standard GNOME style for now. It is in early development: the GUI is in progress and does not control any hardware yet.

## Roadmap

- [ ] Finish the full GUI
- [ ] Live laptop illustration that changes as you customize the lights, like in AWCC
- [ ] Thermal profile and fan profile controls
- [ ] Full lights control
- [ ] Bring the devices supported by [T-Troll's alien-tools](https://github.com/T-Troll/alien-tools) to Linux, one protocol at a time:
  - [ ] ACPI (v0): Aurora R6 and R7 desktops
  - [ ] API v2: older laptops, such as the M14x and M17x
  - [ ] API v3: laptops such as the 15 R5
  - [ ] API v4: lights on modern laptops and desktops (m-series, x-series, Dell G-series, Aurora R8 and newer)
  - [ ] API v5: per-key RGB laptop keyboards
  - [ ] API v6: monitors
  - [ ] API v7: mice
  - [ ] API v8: external keyboards
- [ ] Dynamic game lighting: when a game opens, the lights match the main colour of its cover art
- [ ] A toggle to turn each of these features off

## Not planned

Undervolting and similar CPU tuning. Dedicated Linux tools such as [throttled](https://github.com/erpalma/throttled) and [intel-undervolt](https://github.com/kitsunyan/intel-undervolt) already do this better on supported Intel CPUs.

## License

[MIT](LICENSE)
