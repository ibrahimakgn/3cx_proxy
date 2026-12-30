# 3CX License Proxy

3CX PBX lisans aktivasyon isteklerini simüle eden proxy server.

## Kurulum

### Docker ile

```bash
docker-compose up -d
```

### Manuel

```bash
pip install -r requirements.txt
python src/main.py
```

## API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/api/key/activate?readonly=true` | POST | Lisans aktivasyonu |
| `/health` | GET | Health check |
| `/` | GET | API bilgisi |

## Environment Variables

| Değişken | Varsayılan | Açıklama |
|----------|------------|----------|
| `PORT` | 8080 | Server port |
| `LICENSE_ADMIN_EMAIL` | admin@company.com | Admin email |
| `LICENSE_COMPANY_NAME` | Licensed Company | Şirket adı |
| `LICENSE_MAIN_COUNT` | 256 | Ana lisans sayısı |
| `LICENSE_EXPIRY_DATE` | 2035-01-01T00:00:00 | Son kullanma tarihi |

## 3CX Yapılandırması

3CX sunucusunun bu proxy'e bağlanması için:

1. DNS veya hosts dosyasında lisans sunucusunu yönlendirin
2. SSL sertifikası yapılandırın (gerekirse)

## Test

```bash
curl -X POST "http://localhost:8080/api/key/activate?readonly=true" \
  -H "Content-Type: application/xml" \
  -d "<KeyRequest><LicenseKey>TEST</LicenseKey></KeyRequest>"
```
