# NetGuard — джерела фотографій пристроїв

У каталозі використовуються справжні фотографії конкретних моделей, а не SVG для кожного роутера чи камери. SVG у `assets/` є лише резервними зображеннями, які показуються, якщо всі джерела конкретного фото не відповіли або для профілю немає модельного фото.

## Роутери та шлюзи

- TP-Link Archer C20 — офіційний медіасервер TP-Link: https://static.tp-link.com/upload/image-line/Archer_C20_US_6.0_01_large_20241212082652a.jpg
- TP-Link Archer AX55 — https://i.ebayimg.com/images/g/-hgAAOSwpEFk4N0R/s-l1200.jpg (альтернатива того самого AX55: https://cdn.adarccomputer.com/media/products/product-attachments/7/1/71q6rzg-ewl._ac_sl1500.png)
- ASUS RT-AX86U Pro — https://img.openshop.com.hk/s2/202303/6423aafd91db5.jpg
- NETGEAR Nighthawk R7000 — https://hardware.info/images/articles/Router%20klassiek%20stand-alone%20Netgear%20Nighthawk%20R7000.jpg
- D-Link DIR-850L — https://img.ricardostatic.ch/images/8e015474-a1d1-41ca-8ecf-4df6c27afd8d/t_1000x750/d-link-dir-850l-wlan-router
- Zyxel VMG8825-B50B — https://www.zyxel.com/library/assets/products/vmg8825-b-series/img_vmg8825-b50b_f_600.png
- Tenda AC11 — https://static-01.daraz.com.bd/p/92beeef69a9768b38385e1871d86b986.jpg
- Keenetic Giga KN-1010 — https://e-katalog.pl/jpg_zoom1/1746098.jpg
- Huawei WiFi AX3 — https://data.clickforshop.it/imgprodotto/huawei-ws7200-20-ax3-router-wi-fi-colore-bianco_337299.jpg
- Xiaomi Router AX3000 — https://product.hstatic.net/200000547447/product/router-wifi-6-xiaomi-ax3000-1_0b117d11e05d4e66b9207af02d76ce61_f6de363c39d14ffcb3b695ad2c45dbc3_master.jpg
- MikroTik hAP ax³ — https://cdn.jmt.bg/images/products/81000/full/332403/mikrotik-hap-ax3-c53uig-5hpaxd2hpaxd-poe-vpn-1x2-5-gigabit-ethernet-1.jpg
- Ubiquiti UniFi Dream Router — https://cdn11.bigcommerce.com/s-zbabt7ht4y/images/stencil/1280x1280/products/60999/102382/ubiquiti-udr__29447.1678780902.jpg?c=2
- Fortinet FortiGate 60F — https://cdn.salla.sa/xyVVe/3ac69999-9c68-4edc-bafe-ca9891400403-1000x1000-TRDSyDj3XnEeIEgEy9TF4PdlERHoaqdsNOt0NZJX.jpg
- OpenWrt One — https://www.androidpimp.com/wp-content/uploads/2024/12/OpenWrt-One-1536x1152.jpg

## Камери

- Hikvision DS-2CD2042WD-I — https://down-id.img.susercontent.com/file/29391674d6686897dd415ebb513cbca1
- Dahua IPC-HFW2441T-AS — https://www.bogazicibilgisayar.com.tr/idea/fa/34/myassets/products/143/1768206325-da715b41c52c382ea0c3-1.png?revision=1775888783 (альтернатива того самого Dahua: https://i.ebayimg.com/images/g/5CkAAOSwmIxm4Bmn/s-l1200.jpg)
- Reolink RLC-410W — https://media2.nbb-cdn.de/images/products/410w-dual-mode-wifi_edc8.jpg
- D-Link DCS-930L — https://www.dlink.com.tr/up/prod_fotos/DCS-930L_Front.jpg
- Axis P3265-LVE — фото-приклад шукається/використовується тільки у відповідному профілі; якщо джерело недоступне, показується локальна ілюстрація IP-камери.

## Комутатор на головній сторінці

- TP-Link Omada TL-SG2210MP — https://platincdn.com/3393/pictures/DXYDC16256_tp-link-omada-tl-sg2210mp-10port-gigabi.jpg

## Поведінка fallback

Кожне фото підписане назвою саме тієї моделі, яку воно показує. Резервні URL у картці ведуть на ту саму модель, а не на інший бренд. Якщо всі джерела помилкові або недоступні, NetGuard показує відповідну локальну SVG-ілюстрацію та повідомляє, що фотографія моделі недоступна. Не використовується чужа фотографія замість відсутньої.

Фотографії зараз підключаються з зовнішніх HTTPS-джерел і не включені як бінарні JPG/PNG у ZIP. Доступність сторонніх серверів може змінюватися; локальні SVG-заглушки в `assets/` працюють офлайн.
