#!/usr/bin/env python3
"""
3CX License Proxy Server
========================
3CX PBX lisans aktivasyon isteklerini simüle eder ve geçerli XML yanıt döner.

Endpoints:
  POST /api/key/activate?readonly=true  - Lisans aktivasyonu
  POST /api/key/activate                - Lisans aktivasyonu
  GET  /health                          - Health check
  GET  /                                - API bilgisi
"""

import os
import uuid
import datetime
from typing import Optional
from fastapi import FastAPI, Request, Response, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(
    title="3CX License Proxy",
    description="3CX PBX License Activation Proxy Server",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# License Configuration - Environment variables ile override edilebilir
LICENSE_CONFIG = {
    "admin_email": os.getenv("LICENSE_ADMIN_EMAIL", "admin@company.com"),
    "company_name": os.getenv("LICENSE_COMPANY_NAME", "Licensed Company"),
    "contact_name": os.getenv("LICENSE_CONTACT_NAME", "Admin User"),
    "country_id": os.getenv("LICENSE_COUNTRY_ID", "TR"),
    "country_name": os.getenv("LICENSE_COUNTRY_NAME", "Turkey"),
    "email": os.getenv("LICENSE_EMAIL", "admin@company.com"),
    "facility_id": os.getenv("LICENSE_FACILITY_ID", "XXXXX-XXXXX-XXXXX-XXXXX-XXXXX"),
    "pbx_domain": os.getenv("LICENSE_PBX_DOMAIN", "pbx.company.com"),
    "wm_domain": os.getenv("LICENSE_WM_DOMAIN", "wm.company.com"),
    "reseller_name": os.getenv("LICENSE_RESELLER_NAME", "3CX Partner"),
    "telephone": os.getenv("LICENSE_TELEPHONE", "+90 000 000 00 00"),
    "product_code": os.getenv("LICENSE_PRODUCT_CODE", "3CXPSPROFENTSPLA"),
    "main_licenses": int(os.getenv("LICENSE_MAIN_COUNT", "256")),
    "expiry_date": os.getenv("LICENSE_EXPIRY_DATE", "2035-01-01T00:00:00"),
}


def generate_api_token() -> str:
    """128 karakterlik API token üret"""
    return uuid.uuid4().hex.upper() * 4


def generate_activation_xml(config: dict) -> str:
    """3CX ActivationData XML yanıtı üret"""

    api_token = generate_api_token()
    first_activated = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    xml = f'''<ActivationData xmlns:i="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://types.3cx.com/key/2012/01/10">
  <AdminEmail>{config["admin_email"]}</AdminEmail>
  <AlreadyActivated>true</AlreadyActivated>
  <ApiToken>{api_token}</ApiToken>
  <AutoRenew>false</AutoRenew>
  <CompanyName>{config["company_name"]}</CompanyName>
  <ContactName>{config["contact_name"]}</ContactName>
  <CountryID>{config["country_id"]}</CountryID>
  <CountryName>{config["country_name"]}</CountryName>
  <Domains>
    <Custom i:nil="true" />
    <Is3CXHostedPBX i:nil="true" />
    <KnownCustomFqdn>true</KnownCustomFqdn>
    <PBX>{config["pbx_domain"]}</PBX>
    <PBXDomainCode>tr</PBXDomainCode>
    <WM>{config["wm_domain"]}</WM>
    <WMDomainCode>net</WMDomainCode>
    <WMPortalManagedViaWCSDirector>false</WMPortalManagedViaWCSDirector>
  </Domains>
  <Email>{config["email"]}</Email>
  <FacilityId>{config["facility_id"]}</FacilityId>
  <FirstActivated>{first_activated}</FirstActivated>
  <Modules>
    <Module>
      <CanExpire>true</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>9</LicenseTypeID>
          <Licenses>{config["main_licenses"]}</Licenses>
          <Unlimited>false</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>MAIN</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>false</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate i:nil="true" />
      <Licensing>
        <Licensing>
          <LicenseTypeID>7</LicenseTypeID>
          <Licenses>512</Licenses>
          <Unlimited>false</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>SECONDARY</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>true</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>4</LicenseTypeID>
          <Licenses>512</Licenses>
          <Unlimited>false</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>TERTIARY</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>true</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing />
      <ModuleCode>MAINTENANCE</ModuleCode>
      <Months i:nil="true" />
      <Years>20</Years>
    </Module>
    <Module>
      <CanExpire>false</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>14</LicenseTypeID>
          <Licenses>1</Licenses>
          <Unlimited>true</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>TCXAI</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>false</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>16</LicenseTypeID>
          <Licenses>1</Licenses>
          <Unlimited>true</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>CFD</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>false</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>17</LicenseTypeID>
          <Licenses>1</Licenses>
          <Unlimited>true</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>SUPPORTPACKAGE</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
    <Module>
      <CanExpire>false</CanExpire>
      <Days i:nil="true" />
      <Demo>false</Demo>
      <Expired>false</Expired>
      <ExpiryDate>{config["expiry_date"]}</ExpiryDate>
      <Licensing>
        <Licensing>
          <LicenseTypeID>19</LicenseTypeID>
          <Licenses>1</Licenses>
          <Unlimited>true</Unlimited>
        </Licensing>
      </Licensing>
      <ModuleCode>BRANDING</ModuleCode>
      <Months i:nil="true" />
      <Years i:nil="true" />
    </Module>
  </Modules>
  <ProductBuild>1801</ProductBuild>
  <ProductCode>{config["product_code"]}</ProductCode>
  <ProductMajorVer>20</ProductMajorVer>
  <ProductMinorVer>0</ProductMinorVer>
  <ResellerName>{config["reseller_name"]}</ResellerName>
  <ResellerSupportCustID>100000</ResellerSupportCustID>
  <ReviewStatus>1</ReviewStatus>
  <Telephone>{config["telephone"]}</Telephone>
</ActivationData>'''

    return xml


@app.get("/")
async def root():
    """API bilgisi"""
    return {
        "name": "3CX License Proxy",
        "version": "1.0.0",
        "endpoints": {
            "activate": "POST /api/key/activate?readonly=true",
            "health": "GET /health"
        },
        "config": {
            "company": LICENSE_CONFIG["company_name"],
            "licenses": LICENSE_CONFIG["main_licenses"],
            "expiry": LICENSE_CONFIG["expiry_date"]
        }
    }


@app.get("/health")
async def health():
    """Health check"""
    return {"status": "healthy", "timestamp": datetime.datetime.utcnow().isoformat()}


@app.post("/api/key/activate")
async def activate_license(
    request: Request,
    readonly: Optional[str] = Query(None)
):
    """3CX Lisans aktivasyonu"""

    # Request body'yi oku (opsiyonel log için)
    try:
        body = await request.body()
        print(f"[ACTIVATE] Received request: {len(body)} bytes")
        if body:
            print(f"[ACTIVATE] Body preview: {body[:500].decode('utf-8', errors='ignore')}...")
    except Exception as e:
        print(f"[ACTIVATE] Error reading body: {e}")

    # XML yanıt üret
    xml_response = generate_activation_xml(LICENSE_CONFIG)

    return Response(
        content=xml_response,
        media_type="application/xml; charset=utf-8",
        headers={
            "Cache-Control": "no-store",
            "X-License-Proxy": "1.0.0"
        }
    )


@app.api_route("/api/key/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def catch_all_key_api(request: Request, path: str):
    """Diğer /api/key/* isteklerini yakala"""
    print(f"[CATCH-ALL] {request.method} /api/key/{path}")

    xml_response = generate_activation_xml(LICENSE_CONFIG)
    return Response(
        content=xml_response,
        media_type="application/xml; charset=utf-8"
    )


_FQDN_REQUESTS = {}  # Store RequestId -> request data for status poll


def _load_cert_pem() -> str:
    """Try multiple paths for TLS cert PEM (used in FqdnCreationResult)."""
    for p in (
        "/certs/activate.3cx.com.crt",
        "/app/certs/activate.3cx.com.crt",
        os.getenv("CERT_PEM_PATH", ""),
    ):
        if not p:
            continue
        try:
            with open(p, "r") as f:
                return f.read()
        except Exception:
            continue
    # fallback: embedded cert via env var
    return os.getenv("CERT_PEM", "")


def _build_fqdn_result(body_data: dict) -> dict:
    """FqdnCreationResult - returned by status poll endpoint.

    Schema from 3CX.IpUpdater.dll:
      ErrorMessage, ErrorMessageCode, WebmeetingFqdn, CertificateInPemFormat,
      CertificateInDerFormat, RegenerateCertificateExpiredInDays, FqdnCreationResultType
    """
    external_fqdn = body_data.get("ExternalFqdn") or body_data.get("externalFqdn") or ""
    custom_fqdn = body_data.get("CustomFqdn") or body_data.get("customFqdn") or ""
    webmeeting_fqdn = external_fqdn or custom_fqdn or "k2m.3cx.com.tr"
    cert_pem = _load_cert_pem()

    return {
        "ErrorMessage": None,
        "ErrorMessageCode": 0,
        "WebmeetingFqdn": webmeeting_fqdn,
        "CertificateInPemFormat": cert_pem,
        "CertificateInDerFormat": "",
        "RegenerateCertificateExpiredInDays": 365,
        "FqdnCreationResultType": 0,  # 0 = Successful
    }


@app.get("/apiv2/FQDN")
async def apiv2_fqdn_get(
    request: Request,
    requestId: Optional[str] = Query(None),
    requestKey: Optional[str] = Query(None),
):
    """3CX WaitForFqdnCreation poll endpoint: returns FqdnCreationResult."""
    import traceback as _tb
    print(f"[FQDN-STATUS] GET qs={dict(request.query_params)} requestId={requestId}")
    try:
        body_data = _FQDN_REQUESTS.get(requestId or "", {})
        result = _build_fqdn_result(body_data)
        print(f"[FQDN-STATUS] Response keys: {list(result.keys())}")
        return JSONResponse(content=result)
    except Exception as e:
        print(f"[FQDN-STATUS] EXCEPTION: {e!r}")
        print(_tb.format_exc())
        # Degraded fallback so the connection does not get RST
        return JSONResponse(content={
            "ErrorMessage": None,
            "ErrorMessageCode": 0,
            "WebmeetingFqdn": "k2m.3cx.com.tr",
            "CertificateInPemFormat": "",
            "CertificateInDerFormat": "",
            "RegenerateCertificateExpiredInDays": 365,
            "FqdnCreationResultType": 0,
        })


@app.post("/apiv2/FQDN")
async def apiv2_fqdn_post(request: Request):
    """3CX PostCreateFqdnRequest endpoint: returns PostCreateFqdnResponse."""
    import json as _json

    body_data = {}
    try:
        body = await request.body()
        print(f"[FQDN] POST request: {len(body)} bytes qs={dict(request.query_params)}")
        if body:
            raw = body.decode('utf-8', errors='ignore')
            print(f"[FQDN] Body: {raw[:1500]}")
            try:
                body_data = _json.loads(raw)
            except Exception:
                pass
    except Exception as e:
        print(f"[FQDN] Error reading body: {e}")

    request_id = uuid.uuid4().hex
    request_key = uuid.uuid4().hex
    _FQDN_REQUESTS[request_id] = body_data

    resp = {
        "RequestId": request_id,
        "RequestKey": request_key,
        "TotalTimeFQDN": 3,
        "ExpectingTimeFQDN": 1,
        "ClientCheckStatusIntervalInSeconds": 1,
    }
    print(f"[FQDN] POST response: {resp}")
    return JSONResponse(content=resp)


@app.post("/apiv2/FQDN/Failover")
async def apiv2_fqdn_failover(request: Request):
    """3CX FQDN failover endpoint (passiveFailoverMode)."""
    try:
        body = await request.body()
        print(f"[FQDN-FAILOVER] POST: {body[:500].decode('utf-8', errors='ignore')}")
    except Exception:
        pass
    request_id = uuid.uuid4().hex
    request_key = uuid.uuid4().hex
    return JSONResponse(content={
        "RequestId": request_id,
        "RequestKey": request_key,
        "TotalTimeFQDN": 3,
        "ExpectingTimeFQDN": 1,
        "ClientCheckStatusIntervalInSeconds": 1,
    })


@app.api_route("/apiv2/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def apiv2_catchall(request: Request, path: str):
    """Tum /apiv2/* isteklerini yakala - 3CX'in cesitli endpoint'leri"""
    try:
        body = await request.body()
        print(f"[APIV2] {request.method} /apiv2/{path} - {len(body)} bytes")
        if body:
            print(f"[APIV2] Body: {body[:500].decode('utf-8', errors='ignore')}")
    except Exception as e:
        print(f"[APIV2] Error: {e}")

    return JSONResponse(content={"Result": "OK", "Status": 0})


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def global_catchall(request: Request, path: str):
    """Tum diger istekleri yakala ve logla"""
    try:
        body = await request.body()
        body_preview = body[:200].decode('utf-8', errors='ignore') if body else ""
        print(f"[404-LOG] {request.method} /{path} - headers: {dict(request.headers)}")
        if body:
            print(f"[404-LOG] Body: {body_preview}")
    except Exception as e:
        print(f"[404-LOG] Error: {e}")

    return JSONResponse(content={"status": "ok"}, status_code=200)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    host = os.getenv("HOST", "0.0.0.0")

    print("=" * 60)
    print("3CX License Proxy Server")
    print("=" * 60)
    print(f"Server: http://{host}:{port}")
    print(f"Company: {LICENSE_CONFIG['company_name']}")
    print(f"Licenses: {LICENSE_CONFIG['main_licenses']}")
    print(f"Expiry: {LICENSE_CONFIG['expiry_date']}")
    print("=" * 60)

    uvicorn.run(app, host=host, port=port)
