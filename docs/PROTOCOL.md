# Protocol Discovery

## Objective

Reverse engineer the Urja Meter Ops portal and expose its functionality through a REST API.

---

## Authentication

Observed login through browser.

Possible workflow:

```
Browser
↓

POST Login

↓

Session Cookie

↓

Authenticated Session
```

Authentication appears to rely on cookies maintained during the session.

---

## Session Management

Persistent HTTP session maintained using httpx.Client().

If unauthorized response is received:

- Re-login
- Retry request

---

## Meter Data

Meter information is accessed after successful authentication.

Possible fields

- Meter ID
- Serial Number
- Consumer
- Status
- Location

---

## Consumption

Consumption pages contain

- Date
- Units Consumed
- Reading

Responses may require HTML parsing.

---

## Parsing

BeautifulSoup converts HTML tables into structured JSON.

Whitespace removed.

Numeric values converted into appropriate Python types.

---

## Observations

- Session-based authentication
- Legacy HTML interface
- Requires browser inspection to identify hidden endpoints
- Data normalization required before exposing REST API