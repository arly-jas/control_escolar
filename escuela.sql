DROP DATABASE IF EXISTS escuela;
CREATE DATABASE escuela
    DEFAULT CHARACTER SET utf8mb4
    COLLATE utf8mb4_general_ci;
USE escuela;

SET NAMES utf8mb4;

CREATE TABLE grupo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(10) NOT NULL,
    semestre INT NOT NULL
) ENGINE=InnoDB;

CREATE TABLE alumno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    grupo_id INT NOT NULL,
    matricula VARCHAR(15) NOT NULL UNIQUE,
    nombre VARCHAR(60) NOT NULL,
    apellidos VARCHAR(80) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    CONSTRAINT fk_alumno_grupo
        FOREIGN KEY (grupo_id) REFERENCES grupo(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE docente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE materia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    docente_id INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    CONSTRAINT fk_materia_docente
        FOREIGN KEY (docente_id) REFERENCES docente(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE inscripcion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    alumno_id INT NOT NULL,
    materia_id INT NOT NULL,
    CONSTRAINT fk_inscripcion_alumno
        FOREIGN KEY (alumno_id) REFERENCES alumno(id) ON DELETE CASCADE,
    CONSTRAINT fk_inscripcion_materia
        FOREIGN KEY (materia_id) REFERENCES materia(id) ON DELETE CASCADE,
    CONSTRAINT uq_inscripcion UNIQUE (alumno_id, materia_id)
) ENGINE=InnoDB;

CREATE TABLE calificacion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    inscripcion_id INT NOT NULL,
    parcial INT NOT NULL,
    valor DECIMAL(4,2) NOT NULL,
    CONSTRAINT fk_calificacion_inscripcion
        FOREIGN KEY (inscripcion_id) REFERENCES inscripcion(id) ON DELETE CASCADE,
    CONSTRAINT uq_calificacion UNIQUE (inscripcion_id, parcial)
) ENGINE=InnoDB;

-- GRUPOS
INSERT INTO grupo (id, nombre, semestre) VALUES
(1, '103', 3),
(2, '205', 5);

-- ALUMNOS
INSERT INTO alumno (id, nombre, apellidos, fecha_nacimiento, grupo_id, matricula) VALUES
(1, 'Sofía',    'Ramírez Luna',  '2015-04-12', 1, 'MAT-001'),
(2, 'Mateo',    'Torres Reyes',  '2013-02-10', 2, 'MAT-002'),
(3, 'Diego',    'Hernández Díaz','2021-10-22', 1, 'MAT-003'),
(4, 'Valentina','García Soto',   '2011-06-18', 1, 'MAT-004'),
(5, 'Ángela',   'Aguilar Ortiz', '2014-01-25', 2, 'MAT-005');

-- DOCENTES
INSERT INTO docente (id, nombre) VALUES
(1, 'Pablo'),
(2, 'Esmeralda'),
(3, 'Juan de Dios');

-- MATERIAS
INSERT INTO materia (id, docente_id, nombre) VALUES
(1, 1, 'Historia'),
(2, 2, 'Fisica'),
(3, 3, 'Lenguaje');

-- INSCRIPCIONES 
INSERT INTO inscripcion (id, alumno_id, materia_id) VALUES
(1, 1, 1),
(2, 2, 2),
(3, 3, 3),
(4, 4, 1),
(5, 5, 2);

-- CALIFICACIONES 
INSERT INTO calificacion (inscripcion_id, parcial, valor) VALUES
(1, 2, 10.00),
(2, 1,  8.00),
(3, 3, 10.00),
(4, 1,  9.00),
(5, 2,  7.50);

SELECT 'grupo' AS tabla, COUNT(*) AS filas FROM grupo
UNION ALL SELECT 'alumno',      COUNT(*) FROM alumno
UNION ALL SELECT 'docente',     COUNT(*) FROM docente
UNION ALL SELECT 'materia',     COUNT(*) FROM materia
UNION ALL SELECT 'inscripcion', COUNT(*) FROM inscripcion
UNION ALL SELECT 'calificacion',COUNT(*) FROM calificacion;