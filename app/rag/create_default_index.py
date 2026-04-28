from app.rag.dynamic_ingest import create_index

# Put your default PDF here
DEFAULT_PDF = "app/data/default/default.pdf"

if __name__ == "__main__":
    create_index(DEFAULT_PDF, "default")