# Reflection

## What assumptions did you make?

I assumed the portal authenticates users using session cookies and that meter information is accessible after successful authentication. I also assumed HTML parsing would be required because legacy portals often return server-rendered pages.

---

## Which part was the most difficult?

Reverse engineering the legacy portal was the most challenging part because the internal endpoints and authentication mechanism were not documented.

---

## What would you improve with another day?

I would add Redis caching, Docker support, automated testing, improved retry handling, asynchronous requests, and more comprehensive logging.

---

## What mistake did you make?

Initially I coupled networking logic with parsing logic. Refactoring into separate modules significantly improved maintainability.

---

## What would you criticize about your own submission?

The implementation could benefit from stronger error handling, higher test coverage, better caching strategies, and improved resilience against portal changes.