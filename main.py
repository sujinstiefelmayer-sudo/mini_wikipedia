import wikipediaapi
import difflib

wiki = wikipediaapi.Wikipedia(
    user_agent="MiniWikipedia/1.0 (Python Hackathon)",
    language="de"
)

# start coding here:

def show_menu():
    print( "================================\n")
    print("MINI WIKIPEDIA")
    print( "================================\n")
    print("1. Artikel suchen")
    print("2. Programm beenden\n")
    user_input = input("Deine Auswahl:")
    return user_input

def search_article(search_term):
    page = wiki.page(search_term)
    if page.exists():
        print("Artikel gefunden!")
        print("================================")
        print("ARTIKEL:", page.title)
        print("================================\n")
        print(page.summary[:500])
        print("\n... Weiterlesen unter:")
        print(page.fullurl)
    else:
        #print("Artikel nicht gefunden!")
        show_suggestions(search_term)

def main():
    while True:
        user_input = show_menu()

        if user_input == "1":
            search_term = input("Was möchtest du suchen?").strip()
            if not search_term:
                print("Bitte gib ein Thema ein nachdem du Suchen möchtest")
            elif search_term.lower() == "exit":
                break
            else:
                search_article(search_term)
        elif user_input == "2":
          break
        else:
          print("Ungültige Auswahl. Bitte 1 oder 2 eingeben!\n")

def show_suggestions(search_term):
    results = wiki.search(
                search_term,
                info=["totalhits", "suggestion"],
                enable_rewrites=True
                )
    print(f"Es wurden {results.totalhits} Suchergebnisse gefunden.")

    titles = list(results.pages.keys())
    suggestions = difflib.get_close_matches(
      search_term,
       titles,
      n=3,
      cutoff=0.6
    )
    if not suggestions:
        print("Keine passenden Suchvorschläge gefunden.")
        return

    print(f"Meintest du {suggestions[0]}?")
    print("Bitte gib die Nummer des gewünschten Artikels ein:")

    #for suggestion in suggestions[1:]:
        #print(f"Alternative: {suggestion}")
    for number, suggestion in enumerate(suggestions, start=1):
        print(f"{number}. {suggestion}")
    while True:
        choice = input("Deine Auswahl: ")

        try:
            choice = int(choice)

            if 1 <= choice <= len(suggestions):
                selected_title = suggestions[choice - 1]
                search_article(selected_title)
                return
            else:
                print("Bitte wähle eine Zahl aus der angezeigten Liste.")

        except ValueError:
            print("Bitte gib eine gültige Zahl ein.")



main()
