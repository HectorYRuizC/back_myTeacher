from django.core.management.base import BaseCommand
from accounts.models import User, TutorProfile
from tutors.models import Availability


COLOMBIAN_CITIES = {
    "Bogotá": {"lat": 4.7110, "lng": -74.0721},
    "Medellín": {"lat": 6.2476, "lng": -75.5658},
    "Cali": {"lat": 3.4516, "lng": -76.5320},
    "Barranquilla": {"lat": 10.9685, "lng": -74.7813},
    "Cartagena": {"lat": 10.3910, "lng": -75.4794},
}

MOCK_TUTORS = [
    {
        "email": "maria.garcia@email.com",
        "password": "password123",
        "full_name": "María García",
        "phone": "+57 300 123 4567",
        "specialty": "Matemáticas",
        "experience": "5 años",
        "education_level": "Licenciatura en Matemáticas",
        "subjects": ["Álgebra", "Cálculo", "Geometría", "Estadística"],
        "bio": "Profesora apasionada por las matemáticas con experiencia en preparación para exámenes universitarios.",
        "modality": "both",
        "hourly_rate": 25000,
        "status": "approved",
        "rating": 4.8,
        "review_count": 45,
        "address": "Calle 72 #10-34, Bogotá",
        "city": "Bogotá",
        "schedule": [
            ("Lunes", "09:00", "17:00"),
            ("Miércoles", "09:00", "17:00"),
            ("Viernes", "14:00", "18:00"),
        ],
    },
    {
        "email": "carlos.lopez@email.com",
        "password": "password123",
        "full_name": "Carlos López",
        "phone": "+57 310 234 5678",
        "specialty": "Programación",
        "experience": "8 años",
        "education_level": "Ingeniería de Sistemas",
        "subjects": ["Python", "JavaScript", "React", "Node.js", "SQL"],
        "bio": "Desarrollador senior con experiencia enseñando Python, JavaScript y desarrollo web.",
        "modality": "online",
        "hourly_rate": 35000,
        "status": "approved",
        "rating": 4.9,
        "review_count": 67,
        "address": "Avenida Poblado #45-23, Medellín",
        "city": "Medellín",
        "schedule": [
            ("Martes", "15:00", "20:00"),
            ("Jueves", "15:00", "20:00"),
            ("Sábado", "10:00", "14:00"),
        ],
    },
    {
        "email": "ana.martinez@email.com",
        "password": "password123",
        "full_name": "Ana Martínez",
        "phone": "+57 320 345 6789",
        "specialty": "Inglés",
        "experience": "10 años",
        "education_level": "Filología Inglesa",
        "subjects": ["Inglés conversacional", "Gramática", "TOEFL", "Cambridge"],
        "bio": "Profesora certificada TESOL con experiencia preparando estudiantes para TOEFL y Cambridge.",
        "modality": "both",
        "hourly_rate": 30000,
        "status": "approved",
        "rating": 5.0,
        "review_count": 89,
        "address": "Carrera 15 #85-24, Bogotá",
        "city": "Bogotá",
        "schedule": [
            ("Lunes", "08:00", "12:00"),
            ("Miércoles", "08:00", "12:00"),
            ("Viernes", "08:00", "12:00"),
        ],
    },
    {
        "email": "david.rodriguez@email.com",
        "password": "password123",
        "full_name": "David Rodríguez",
        "phone": "+57 315 456 7890",
        "specialty": "Física",
        "experience": "6 años",
        "education_level": "Física Aplicada",
        "subjects": ["Física I", "Física II", "Mecánica", "Termodinámica"],
        "bio": "Físico especializado en mecánica clásica y cuántica.",
        "modality": "presencial",
        "hourly_rate": 28000,
        "status": "approved",
        "rating": 4.7,
        "review_count": 34,
        "address": "Avenida Poblado #45-23, Medellín",
        "city": "Medellín",
        "schedule": [
            ("Martes", "10:00", "16:00"),
            ("Jueves", "10:00", "16:00"),
        ],
    },
    {
        "email": "sofia.hernandez@email.com",
        "password": "password123",
        "full_name": "Sofía Hernández",
        "phone": "+57 305 567 8901",
        "specialty": "Química",
        "experience": "4 años",
        "education_level": "Química Farmacéutica",
        "subjects": ["Química General", "Química Orgánica", "Bioquímica"],
        "bio": "Química con pasión por la enseñanza.",
        "modality": "both",
        "hourly_rate": 26000,
        "status": "approved",
        "rating": 4.6,
        "review_count": 28,
        "address": "Calle 5 #36-08, Cali",
        "city": "Cali",
        "schedule": [
            ("Lunes", "14:00", "19:00"),
            ("Viernes", "14:00", "19:00"),
        ],
    },
]


class Command(BaseCommand):
    help = "Seed mock tutors identical to frontend mock"

    def handle(self, *args, **kwargs):
        for t in MOCK_TUTORS:
            if User.objects.filter(email=t["email"]).exists():
                self.stdout.write(f"{t['email']} ya existe, saltando...")
                continue

            user = User.objects.create(
                email=t["email"],
                full_name=t["full_name"],
                phone=t["phone"],
                role="tutor",
            )
            user.set_password(t["password"])
            user.save()

            coords = COLOMBIAN_CITIES.get(t["city"], {"lat": None, "lng": None})

            tutor = TutorProfile.objects.create(
                user=user,
                specialty=t["specialty"],
                experience=t["experience"],
                education_level=t["education_level"],
                subjects=", ".join(t["subjects"]),
                bio=t["bio"],
                modality=t["modality"],
                hourly_rate=t["hourly_rate"],
                status=t["status"],
                rating=t["rating"],
                review_count=t["review_count"],
                address=t["address"],
                lat=coords["lat"],
                lng=coords["lng"],
            )

            # Crear disponibilidad
            for day, start, end in t["schedule"]:
                Availability.objects.create(
                    tutor=tutor,
                    day=day,
                    start_time=start,
                    end_time=end,
                )

            self.stdout.write(f"✓ Tutor creado: {t['full_name']}")
