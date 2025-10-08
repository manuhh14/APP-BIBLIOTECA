import psycopg2

class Database:
    def __init__(self):
        try:
            self.conn = psycopg2.connect(
                host="127.0.0.1",
                dbname="biblioteca_db",
                user="postgres",
                password="1393",
                port="5432"
            )
            self.cursor = self.conn.cursor()
            print(" Conexión exitosa a PostgreSQL")
        except Exception as e:
            print(" Error al conectar con la base de datos:", e)

    # Obtener todos los libros
    def obtener_libros(self):
        try:
            self.cursor.execute("""
                SELECT L.id_libro, L.titulo, L.año_publicacion, A.nombre, C.nombre, E.nombre, L.stock
                FROM Libros L
                LEFT JOIN Autores A ON L.id_autor = A.id_autor
                LEFT JOIN Categorias C ON L.id_categoria = C.id_categoria
                LEFT JOIN Editoriales E ON L.id_editorial = E.id_editorial
                ORDER BY L.id_libro;
            """)
            return self.cursor.fetchall()
        except Exception as e:
            print(" Error al obtener libros:", e)
            return []

    # Insertar nuevo libro
    def agregar_libro(self, titulo, año, id_autor, id_categoria, id_editorial, stock=1):
        try:
            self.cursor.execute("""
                INSERT INTO Libros (titulo, año_publicacion, id_autor, id_categoria, id_editorial, stock)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (titulo, año, id_autor, id_categoria, id_editorial, stock))
            self.conn.commit()
            print(" Libro agregado correctamente.")
        except Exception as e:
            print(" Error al agregar libro:", e)
            self.conn.rollback()