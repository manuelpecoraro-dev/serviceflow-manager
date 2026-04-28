from app.services.report_service import build_advanced_report
from app.utils.display import print_key_value, print_title


def show_clients_report(clients_report: dict):
    print_title("REPORT CLIENTI")

    print_key_value("Clienti totali", clients_report.get("total_clients"))
    print_key_value("Clienti attivi", clients_report.get("active_clients"))
    print_key_value("Clienti non attivi", clients_report.get("inactive_clients"))


def show_requests_summary_report(requests_report: dict):
    print_title("REPORT RICHIESTE - SINTESI")

    print_key_value("Richieste totali", requests_report.get("total_requests"))
    print_key_value("Richieste aperte", requests_report.get("open_requests"))
    print_key_value("Richieste completate", requests_report.get("completed_requests"))
    print_key_value("Richieste annullate", requests_report.get("cancelled_requests"))
    print_key_value(
        "Percentuale completamento",
        f"{requests_report.get('completion_rate')}%"
    )


def show_requests_by_status_report(requests_by_status: dict):
    print_title("RICHIESTE PER STATO")

    for status, total in requests_by_status.items():
        print_key_value(status, total)


def show_requests_by_priority_report(requests_by_priority: dict):
    print_title("RICHIESTE PER PRIORITÀ - STORICO")

    for priority, total in requests_by_priority.items():
        print_key_value(priority, total)


def show_open_requests_by_priority_report(open_requests_by_priority: dict):
    print_title("RICHIESTE APERTE PER PRIORITÀ")

    for priority, total in open_requests_by_priority.items():
        print_key_value(priority, total)


def show_open_workload_report(open_workload: dict):
    print_title("WORKLOAD APERTO PER TECNICO")

    if not open_workload:
        print("Nessun workload aperto per tecnico.")
        return

    for technician, total in open_workload.items():
        print_key_value(technician, total)


def show_inactive_technician_workload_alert(inactive_workload: dict):
    print_title("ATTENZIONE - WORKLOAD SU TECNICI NON ATTIVI")

    if not inactive_workload:
        print("Nessuna richiesta aperta assegnata a tecnici non attivi.")
        return

    print("Sono presenti richieste aperte assegnate a tecnici non attivi.")
    print("Valuta la riassegnazione operativa.")
    print("-----------------------------------")

    for technician, total in inactive_workload.items():
        print_key_value(f"{technician} - richieste aperte da riassegnare", total)


def show_top_technician_report(top_technician: dict | None):
    print_title("TECNICO CON PIÙ RICHIESTE ASSEGNATE")

    if not top_technician:
        print("Nessuna richiesta assegnata a tecnici.")
        return

    print_key_value("Tecnico", top_technician.get("technician"))
    print_key_value(
        "Totale richieste assegnate",
        top_technician.get("total_assigned_requests")
    )


def show_advanced_report_flow():
    try:
        report = build_advanced_report()

        show_clients_report(report["clients"])
        show_requests_summary_report(report["requests"])
        show_requests_by_status_report(report["requests_by_status"])
        show_requests_by_priority_report(report["requests_by_priority"])
        show_open_requests_by_priority_report(report["open_requests_by_priority"])
        show_open_workload_report(report["open_workload_by_technician"])
        show_inactive_technician_workload_alert(
            report["inactive_technician_workload"]
        )
        show_top_technician_report(report["top_technician"])

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def manage_reports_menu():
    menu_running = True

    while menu_running:
        print("-----------------------------------")
        print("REPORT")
        print("-----------------------------------")
        print("1. Report operativo avanzato")
        print("0. Torna al menu principale")
        print("-----------------------------------")

        choice = input("Seleziona opzione: ").strip()

        if choice == "1":
            show_advanced_report_flow()

        elif choice == "0":
            menu_running = False

        else:
            print("Opzione non valida.")