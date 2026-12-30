#!/bin/bash
# 3CX License Server Redirect Script
# Bu script 3CX sunucusunda hosts dosyasını günceller
#
# Kullanım (3CX Linux sunucusunda):
#   sudo bash setup_hosts.sh

PROXY_IP="YOUR_PROXY_SERVER_IP"  # 3cxproxy.k2msoftware.com'un IP adresi

# Mevcut IP'yi al
PROXY_IP=$(dig +short 3cxproxy.k2msoftware.com | head -1)

if [ -z "$PROXY_IP" ]; then
    echo "HATA: 3cxproxy.k2msoftware.com IP adresi alınamadı"
    exit 1
fi

echo "Proxy IP: $PROXY_IP"

# Yedek al
cp /etc/hosts /etc/hosts.backup.$(date +%Y%m%d_%H%M%S)

# Mevcut 3cx.com yönlendirmelerini temizle
sed -i '/activate.3cx.com/d' /etc/hosts
sed -i '/licensing.3cx.com/d' /etc/hosts
sed -i '/license.3cx.com/d' /etc/hosts

# Yeni yönlendirmeleri ekle
echo "" >> /etc/hosts
echo "# 3CX License Proxy Redirect" >> /etc/hosts
echo "$PROXY_IP activate.3cx.com" >> /etc/hosts
echo "$PROXY_IP licensing.3cx.com" >> /etc/hosts
echo "$PROXY_IP license.3cx.com" >> /etc/hosts

echo "Hosts dosyası güncellendi:"
grep "3cx.com" /etc/hosts

echo ""
echo "3CX servislerini yeniden başlatın:"
echo "  systemctl restart 3cxSystemService"
