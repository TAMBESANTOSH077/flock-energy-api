from bs4 import BeautifulSoup


def parse_meter_list(html: str):
    soup = BeautifulSoup(html, "lxml")

    meters = []

    table = soup.find("table")

    if not table:
        return meters

    rows = table.find_all("tr")[1:]

    for row in rows:
        cols = row.find_all("td")

        if len(cols) < 4:
            continue

        meters.append({
            "id": cols[0].text.strip(),
            "serial_number": cols[1].text.strip(),
            "consumer_name": cols[2].text.strip(),
            "status": cols[3].text.strip()
        })

    return meters