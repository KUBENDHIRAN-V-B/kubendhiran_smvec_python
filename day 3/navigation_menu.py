a = input("enter: ").strip().lower()
match a:
    case "home":
        print("Home tab")
    case "search":
        print("Search tab")
    case "reel":
        print("Reels page")
    case "profile":
        print("Profile tab")
    case "message":
        print("Message tab")
    case _:
        print("give correct option")
