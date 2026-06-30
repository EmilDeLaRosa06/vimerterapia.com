from pathlib import Path
import re


def read_text_safely(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8", "cp1252", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


replacements = {
    'lang="en"': 'lang="es"',
    'Skip to main content': 'Saltar al contenido principal',
    'About': 'Nosotros',
    'Therapists': 'Terapeutas',
    'Services': 'Servicios',
    'Testimonials': 'Testimonios',
    'Gallery': 'Galería',
    'FAQ': 'Preguntas frecuentes',
    'Contact': 'Contacto',
    'Home': 'Inicio',
    'Menu': 'Menú',
    'Contactoo': 'Contacto',
    'M?s informaci?n': 'Más información',
    'More information': 'Más información',
    'Learn about our mission, our spa philosophy, and the premium wellness experience we deliver.': 'Descubre nuestra misión, filosofía de spa y la experiencia de bienestar premium que ofrecemos.',
    'Meet experienced professionals who provide personalized care and expert massage therapy.': 'Conoce a profesionales experimentados que brindan cuidado personalizado y terapia de masaje experta.',
    'Discover our signature treatments, from Swedish and deep tissue to hot stone and aromatherapy.': 'Descubre nuestros tratamientos exclusivos, desde sueco y tejido profundo hasta piedras calientes y aromaterapia.',
    'Browse our premium treatment packages and choose the right session for your needs.': 'Explora nuestros paquetes de tratamiento premium y elige la sesión ideal para ti.',
    'Read client reviews and discover why guests trust Vimer Terapia for their wellness rituals.': 'Lee reseñas de clientes y descubre por qué confían en Vimer Terapia para sus rituales de bienestar.',
    'Explore our serene treatment spaces and indulge in a visual preview of the experience.': 'Explora nuestros espacios de tratamiento serenos y disfruta de un adelanto visual de la experiencia.',
    'Welcome': 'Bienvenido',
    'Your luxury massage journey begins here.': 'Tu viaje de masaje de lujo comienza aquí.',
    'Elevated care for body and mind.': 'Cuidado superior para cuerpo y mente.',
    'Book with this Therapist': 'Reserva con este terapeuta',
    'Founder & Executive': 'Fundadora ejecutiva',
    'Designer': 'Diseñador',
    'Wellness Coach': 'Coach de bienestar',
    'Review Vimer Terapia  and luxury massage packages for every type of restorative need.': 'Revisa los precios y paquetes de masaje de Vimer Terapia para cada necesidad restauradora.',
    'Meet the professional massage therapists at Vimer Terapia, with experience, specialties, and care philosophy.': 'Conoce a nuestros terapeutas profesionales en Vimer Terapia, con experiencia, especialidades y filosofía de cuidado.',
    'About Vimer Terapia Terapia de masaje, our mission, values, and premium approach to wellness.': 'Sobre Vimer Terapia, nuestra misión, valores y enfoque premium de bienestar.',
    'Contactoo Vimer Terapia Terapia de masaje for appointments, inquiries, and premium wellness services.': 'Contacto Vimer Terapia para citas, consultas y servicios de bienestar premium.',
    'Explore a gallery of serene Vimer Terapia spaces and treatment moments.': 'Explora una galería de espacios serenos de Vimer Terapia y momentos de tratamiento.',
    'Frequently asked questions about Vimer Terapia massage therapy services and bookings.': 'Preguntas frecuentes sobre los servicios de terapia de masaje y reservas en Vimer Terapia.',
    'What should I wear during my massage?': '¿Qué debo usar durante mi masaje?',
    'How early should I arrive for my appointment?': '¿Cuánto tiempo antes debo llegar a mi cita?',
    'Can I customize my treatment?': '¿Puedo personalizar mi tratamiento?',
    'Do you offer gift certificates?': '¿Ofrecen certificados de regalo?',
    'You may wear comfortable undergarments or disrobe to your comfort. Tu terapeuta te mantendrá cubierto en todo momento para tu privacidad y comodidad.': 'Puedes usar ropa interior cómoda o desnudarte hasta donde te sientas cómodo. Tu terapeuta te mantendrá cubierto en todo momento para tu privacidad y comodidad.',
    'Contact us directly and we will prepare a refined gift package for your recipient.': 'Contáctanos directamente y prepararemos un paquete de regalo refinado para tu destinatario.',
    'Vimer Terapia is a premium massage sanctuary built around expert therapists, personalized wellness, and a warm, inviting atmosphere. We blend healing modalities with luxurious spa rituals to elevate every visit into a moment of restoration.': 'Vimer Terapia es un santuario de masaje premium construido alrededor de terapeutas expertos, bienestar personalizado y una atmósfera cálida y acogedora. Combinamos modalidades curativas con rituales de spa lujosos para elevar cada visita a un momento de restauración.',
    'Our mission is to help every guest release tension, restore vitality, and feel deeply cared for through evidence-based techniques, calming spaces, and a commitment to premium service.': 'Nuestra misión es ayudar a cada cliente a liberar tensión, restaurar vitalidad y sentirse profundamente cuidado mediante técnicas basadas en evidencia, espacios calmantes y un compromiso con el servicio premium.',
    'Contact us': 'Contáctanos',
    'Chat on WhatsApp': 'Chatear en WhatsApp',
    'Booking': 'Reserva',
    'Gift certificates are available.': 'Hay certificados de regalo disponibles.',
    'Your therapist will keep you draped at all times for privacy and warmth.': 'Tu terapeuta te mantendrá cubierto en todo momento para tu privacidad y comodidad.',
}

files = [p for p in Path('.').glob('*.html')]
for path in files:
    text = read_text_safely(path)
    original = text
    for old, new in replacements.items():
        text = text.replace(old, new)
    if text != original:
        print(f'Updated exact replacements in {path}')
    path.write_text(text, encoding='utf-8')

# additional direct fixes for broken accented sequences and Spanish copy
fixes = {
    'Contactoo': 'Contacto',
    'M?s informaci?n': 'Más información',
    'Galer¿a': 'Galería',
    'tensi¿n': 'tensión',
    'relajaci¿n': 'relajación',
    'sanaci¿n': 'sanación',
    'sesi¿n': 'sesión',
    'atenci¿n': 'atención',
    'presi¿n': 'presión',
    'c?lidas': 'cálidas',
    'c?moda': 'cómoda',
    's?b:': 'sáb:',
    'Tel¿fono': 'Teléfono',
    'Direcci¿n': 'Dirección',
    'Env¿anos': 'Envíanos',
    'electr¿nico': 'electrónico',
    'dise¿adas': 'diseñadas',
    'Piedras c¿lidas': 'Piedras cálidas',
    'toque terap¿utico': 'toque terapéutico',
    'Trabajo din¿mico': 'Trabajo dinámico',
    'estr¿s': 'estrés',
    'circulaci¿n': 'circulación',
    'Por qu¿ nos eligen': 'Por qué nos eligen',
    'S¿b:': 'Sáb:',
    'S¿b': 'Sáb',
    'Informaci¿n de contacto': 'Información de contacto',
    'Reserva tu pr¿xima cita o haznos una pregunta.': 'Reserva tu próxima cita o haznos una pregunta.',
    'Correo electr¿nico': 'Correo electrónico',
    'Ubicaci¿n de Vimer Terapia': 'Ubicación de Vimer Terapia',
    'Escenas de serenidad dise¿adas para tu comodidad.': 'Escenas de serenidad diseñadas para tu comodidad.',
    'Sesi?n de masaje relajante': 'Sesión de masaje relajante',
    'Descubre nuestros servicios de masaje premium, incluidos sueco, tejido profundo, piedras calientes, aromaterapia y tratamientos deportivos.': 'Explora nuestros servicios de masaje premium, incluidos sueco, tejido profundo, piedras calientes, aromaterapia y tratamientos deportivos.',
    'galer¿a': 'galería',
    'Galer¿a': 'Galería',
    'dise¿ados': 'diseñados',
    'recuperaci¿n': 'recuperación',
    'sinti¿ndome': 'sintiéndome',
    'f¿sico': 'físico',
    'Movimientos suaves y fluidos para aliviar el estr¿s y restaurar la calma.': 'Movimientos suaves y fluidos para aliviar el estrés y restaurar la calma.',
    'Presi¿n enfocada para liberar tensión muscular profunda y mejorar la movilidad.': 'Presión enfocada para liberar tensión muscular profunda y mejorar la movilidad.',
    'Piedras c¿lidas y toque terap¿utico para profunda relajación y circulaci¿n.': 'Piedras cálidas y toque terapéutico para profunda relajación y circulación.',
    'Trabajo din¿mico para recuperaci¿n, apoyo al rendimiento y resistencia muscular.': 'Trabajo dinámico para recuperación, apoyo al rendimiento y resistencia muscular.',
    'Hay certificados de regalo disponibles. Contacto us directly and we will prepare a refined gift package for your recipient.': 'Hay certificados de regalo disponibles. Contáctanos directamente y prepararemos un paquete de regalo refinado para tu destinatario.',
    'Deeper Relaxation': 'Relajación profunda',
    'Pain Relief': 'Alivio del dolor',
    'Improved Circulation': 'Mejora de la circulación',
    'Balanced Wellbeing': 'Bienestar equilibrado',
    'Classic Renewal': 'Renovación clásica',
    'Deep Rebalance': 'Reequilibrio profundo',
    'Signature Ritual': 'Ritual exclusivo',
    'Por qué nos eligen': 'Por qué nos eligen',
    'Each detail was perfect: the scent, the music, the care. It was the best massage I have ever had.': 'Cada detalle fue perfecto: la fragancia, la música y el cuidado. Fue el mejor masaje que he tenido.',
    'Anna combines intuitive touch with gentle, restorative pressure to help guests unwind and experience deep relaxation.': 'Anna combina el tacto intuitivo con una presión suave y reparadora para ayudar a los huéspedes a relajarse y experimentar una relajación profunda.',
    'Miguel focuses on targeted tension release using precise techniques to support active lifestyles and muscle recovery.': 'Miguel se enfoca en liberar la tensión de forma precisa para apoyar estilos de vida activos y la recuperación muscular.',
    'Mei creates thoughtful rituals that combine soothing heat, fragrance, and movement for tranquil rejuvenation.': 'Mei crea rituales pensados que combinan calor reconfortante, fragancia y movimiento para una renovación tranquila.',
    'Men¿': 'Menú',
    'Secci¿n': 'Sección',
    'Sesi¿n': 'Sesión',
    'Presi¿n': 'Presión',
    'sesi�n': 'sesión',
    'entr�': 'entró',
    'incre�blemente': 'increíblemente',
    'sal�': 'salí',
    '¿Qu�': '¿Qué',
    '¿Cu�nto': '¿Cuánto',
    '¿Puedo': '¿Puedo',
    '¿Ofrecen': '¿Ofrecen',
    'dise�adas': 'diseñadas',
    'dise�ados': 'diseñados',
    'recuperaci�n': 'recuperación',
    'f¿sico': 'físico',
    'circulaci¿n': 'circulación',
    'electr¿nico': 'electrónico',
    'Tel¿fono': 'Teléfono',
    'Direcci¿n': 'Dirección',
    'Env¿anos': 'Envíanos',
    'Ubicaci¿n': 'Ubicación',
    'dise¿adas': 'diseñadas',
    'estr¿s': 'estrés',
    'Piedras c¿lidas': 'Piedras cálidas',
    'toque terap¿utico': 'toque terapéutico',
    'Trabajo din¿mico': 'Trabajo dinámico',
    '¿Qué debo usar durante mi masaje?': '¿Qué debo usar durante mi masaje?',
    '¿Cuánto tiempo antes debo llegar a mi cita?': '¿Cuánto tiempo antes debo llegar a mi cita?',
    '¿Puedo personalizar mi tratamiento?': '¿Puedo personalizar mi tratamiento?',
    '¿Ofrecen certificados de regalo?': '¿Ofrecen certificados de regalo?',
}

for path in files:
    text = read_text_safely(path)
    orig = text
    for old, new in fixes.items():
        text = text.replace(old, new)

    text = text.replace('<span class="sr-only">Men?</span>', '<span class="sr-only">Menú</span>')
    text = text.replace('<li><a href="#contact">Contactoo</a></li>', '<li><a href="#contact">Contacto</a></li>')
    text = text.replace('galer¿a', 'galería')
    text = text.replace('Galer¿a', 'Galería')
    text = text.replace('dise¿ados', 'diseñados')
    text = text.replace('recuperaci¿n', 'recuperación')
    text = text.replace('sinti¿ndome', 'sintiéndome')
    text = text.replace('f¿sico', 'físico')
    text = text.replace('<li><a href="contact.html">Contactoo</a></li>', '<li><a href="contact.html">Contacto</a></li>')
    text = text.replace('<h3>Our Therapists</h3>', '<h3>Nuestros terapeutas</h3>')
    text = text.replace('<a href="therapists.html" class="button button-secondary">Meet the Team</a>', '<a href="therapists.html" class="button button-secondary">Conoce al equipo</a>')
    text = text.replace('Follow Us', 'Síguenos')
    text = text.replace('<h4>Derechos</h4>', '<h4>Derechos</h4>')
    text = text.replace('<h3>Swedish Massage</h3>', '<h3>Masaje sueco</h3>')
    text = text.replace('<h3>Deep Tissue Massage</h3>', '<h3>Masaje de tejido profundo</h3>')
    text = text.replace('<h3>Hot Stone Massage</h3>', '<h3>Masaje con piedras calientes</h3>')
    text = text.replace('<h3>Aromatherapy Massage</h3>', '<h3>Masaje de aromaterapia</h3>')
    text = text.replace('<h3>Sports Massage</h3>', '<h3>Masaje deportivo</h3>')
    text = text.replace('<p class="experience">12 years experience</p>', '<p class="experience">12 años de experiencia</p>')
    text = text.replace('<p class="experience">9 years experience</p>', '<p class="experience">9 años de experiencia</p>')
    text = text.replace('<p class="experience">14 years experience</p>', '<p class="experience">14 años de experiencia</p>')
    text = text.replace('<p class="specialties"><strong>Specialties:</strong> Swedish, Aromatherapy, Relaxation therapy</p>', '<p class="specialties"><strong>Especialidades:</strong> Sueco, Aromaterapia, Terapia de relajación</p>')
    text = text.replace('<p class="specialties"><strong>Specialties:</strong> Deep tissue, Sports massage, Injury recovery</p>', '<p class="specialties"><strong>Especialidades:</strong> Tejido profundo, Masaje deportivo, Recuperación de lesiones</p>')
    text = text.replace('<p class="specialties"><strong>Specialties:</strong> Hot stone, Shiatsu, Aromatherapy</p>', '<p class="specialties"><strong>Especialidades:</strong> Piedras calientes, Shiatsu, Aromaterapia</p>')
    text = text.replace('<p class="role">Senior Massage Therapist</p>', '<p class="role">Terapeuta de masaje senior</p>')
    text = text.replace('<p class="role">Deep Tissue Specialist</p>', '<p class="role">Especialista en tejido profundo</p>')
    text = text.replace('<p class="role">Wellness & Aromatherapy Expert</p>', '<p class="role">Experta en bienestar y aromaterapia</p>')
    text = text.replace('<a href="contact.html" class="button button-secondary">Book with this Therapist</a>', '<a href="contact.html" class="button button-secondary">Reserva con este terapeuta</a>')
    text = text.replace('¿Qué debo usar durante mi masaje¿', '¿Qué debo usar durante mi masaje?')
    text = text.replace('¿Cuánto tiempo antes debo llegar a mi cita¿', '¿Cuánto tiempo antes debo llegar a mi cita?')
    text = text.replace('¿Puedo personalizar mi tratamiento¿', '¿Puedo personalizar mi tratamiento?')
    text = text.replace('¿Ofrecen certificados de regalo¿', '¿Ofrecen certificados de regalo?')
    text = text.replace('Leer rese¿as', 'Leer reseñas')
    text = text.replace('Por qu¿ nos eligen', 'Por qué nos eligen')
    text = text.replace('css2¿family=', 'css2?family=')
    text = text.replace('embed¿pb=', 'embed?pb=')
    if text != orig:
        print(f'Updated additional fixes in {path}')
    path.write_text(text, encoding='utf-8')
