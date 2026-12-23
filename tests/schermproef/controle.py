"""Optionele controle van de lokale oefenpagina, zonder AI of externe accounts."""
import shutil
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

HTML = Path(__file__).with_name("index.html")
REGELS = [
    ["09:00", "10:00", "Velo · VEL-01", "Strategie", "Ja", "Merkpositionering"],
    ["10:00", "10:30", "Noordlicht · NOOR-02", "Design", "Ja", "Kleurcorrectie"],
    ["11:00", "11:30", "Intern · INT", "Overleg", "Nee", "Teamoverleg"],
]


def controleer(browser, proef):
    pagina = browser.new_page()
    url = "http://localhost/index.html?proef=" + proef
    pagina.route("**/*", lambda route: route.abort())
    pagina.route(url, lambda route: route.fulfill(path=HTML, content_type="text/html; charset=utf-8"))
    pagina.goto(url)
    scherm = pagina.get_by_role("region")
    if proef == "C":
        expect(scherm.get_by_role("cell")).to_have_text(["S-0", *REGELS[0]])
        pagina.close()
        return
    expect(scherm).to_contain_text("Geen registraties")
    verwacht = []
    for nr, velden in enumerate(REGELS, 1):
        begin, eind, project, werktype, declarabel, omschrijving = velden
        pagina.get_by_label("Begin").fill(begin)
        pagina.get_by_label("Eind").fill(eind)
        pagina.get_by_label("Project").select_option(label=project)
        pagina.get_by_label("Werktype").select_option(label=werktype)
        pagina.get_by_label("Declarabel").select_option(label=declarabel)
        pagina.get_by_label("Omschrijving").fill(omschrijving)
        pagina.get_by_role("button", name="Opslaan").click()
        expect(scherm).to_contain_text("Haal de urenstaat op")
        pagina.get_by_role("button", name="Urenstaat ophalen").click()
        if proef == "B" and nr == 2:
            expect(pagina.get_by_role("status")).to_contain_text("Time-out")
            expect(scherm).to_contain_text("Storing")
            break
        verwacht.extend([f"S-{nr}", *velden])
        expect(scherm.get_by_role("cell")).to_have_text(verwacht)
    pagina.reload()
    if proef == "B":
        expect(scherm).to_contain_text("Storing")
    else:
        expect(scherm.get_by_role("cell")).to_have_text(verwacht)
    pagina.locator("summary").click()
    acties = [item.split(" · ")[0] for item in pagina.get_by_role("listitem").all_text_contents()]
    assert acties == ["lezen"] + ["invoer", "opslaan", "lezen"] * nr + ["lezen"], acties
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        executable = shutil.which("google-chrome") or shutil.which("chromium")
        browser = pw.chromium.launch(executable_path=executable)
        for letter in "ABC":
            controleer(browser, letter)
            print(f"Schermproef {letter} geslaagd.")
        browser.close()
