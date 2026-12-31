from sqlalchemy import create_engine, text


class SubjectTable:
    def __init__(self, connection_string):
        self.db = create_engine(connection_string)

    def create(self, title: str) -> int:
        """Создаёт предмет и возвращает его subject_id."""
        conn = self.db.connect()
        trans = conn.begin()
        try:
            # subject_id в локальной БД не автоинкрементный — вычисляем вручную
            max_id = conn.execute(
                text("SELECT COALESCE(MAX(subject_id), 0) FROM subject")
            ).scalar()
            new_id = max_id + 1

            sql = text(
                "INSERT INTO subject (subject_id, subject_title) "
                "VALUES (:id, :title)"
            )
            conn.execute(sql, {"id": new_id, "title": title})
            trans.commit()
            return new_id
        except Exception:
            trans.rollback()
            raise
        finally:
            conn.close()

    def get_by_id(self, subject_id: int):
        """Возвращает словарь с полями предмета или None, если не найден."""
        conn = self.db.connect()
        try:
            sql = text(
                "SELECT subject_id, subject_title FROM subject "
                "WHERE subject_id = :id"
            )
            row = conn.execute(sql, {"id": subject_id}).mappings().first()
            return dict(row) if row else None
        finally:
            conn.close()

    def update_title(self, subject_id: int, new_title: str) -> None:
        """Обновляет название предмета по его ID."""
        conn = self.db.connect()
        trans = conn.begin()
        try:
            sql = text(
                "UPDATE subject SET subject_title = :title "
                "WHERE subject_id = :id"
            )
            conn.execute(sql, {"title": new_title, "id": subject_id})
            trans.commit()
        except Exception:
            trans.rollback()
            raise
        finally:
            conn.close()

    def delete(self, subject_id: int) -> None:
        """Физически удаляет предмет по ID."""
        conn = self.db.connect()
        trans = conn.begin()
        try:
            sql = text("DELETE FROM subject WHERE subject_id = :id")
            conn.execute(sql, {"id": subject_id})
            trans.commit()
        except Exception:
            trans.rollback()
            raise
        finally:
            conn.close()
