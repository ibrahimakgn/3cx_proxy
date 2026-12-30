-- 3CX ERP FQDN Güncelleme Scripti
-- Bu script 3CX'in lisans sunucusunu kendi proxy sunucunuza yönlendirir
--
-- Kullanım:
--   psql -U phonesystem -d database_single -f update_erp_fqdn.sql
--
-- NOT: Önce mevcut değerleri yedekleyin!

-- Mevcut değerleri görüntüle
SELECT instanceparamname, instanceparamvalue
FROM masterprofile_template
WHERE instanceparamname IN ('INST_ERPEXTERNALFQDN', 'INST_ERPINTERNALFQDN', 'INST_ERPFQDNCODE');

-- ERP External FQDN'i proxy sunucusuna yönlendir
UPDATE masterprofile_template
SET instanceparamvalue = '3cxproxy.k2msoftware.com'
WHERE instanceparamname = 'INST_ERPEXTERNALFQDN';

-- ERP Internal FQDN'i de güncelle (opsiyonel - aynı sunucu ise)
UPDATE masterprofile_template
SET instanceparamvalue = '3cxproxy.k2msoftware.com'
WHERE instanceparamname = 'INST_ERPINTERNALFQDN';

-- Güncellenmiş değerleri doğrula
SELECT instanceparamname, instanceparamvalue
FROM masterprofile_template
WHERE instanceparamname IN ('INST_ERPEXTERNALFQDN', 'INST_ERPINTERNALFQDN', 'INST_ERPFQDNCODE');

-- NOT: Değişikliklerin etkili olması için 3CX servislerini yeniden başlatın:
-- systemctl restart 3cxSystemService
