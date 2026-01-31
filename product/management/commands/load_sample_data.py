from django.core.management.base import BaseCommand
from product.models import Category, Product


class Command(BaseCommand):
    help = 'Carrega dados de exemplo no banco'

    def handle(self, *args, **options):
        self.stdout.write('Criando categorias...')
        
        # Criar categorias
        ficcao, _ = Category.objects.get_or_create(
            slug='ficcao',
            defaults={
                'title': 'Ficção',
                'description': 'Livros de ficção literária'
            }
        )
        
        tecnico, _ = Category.objects.get_or_create(
            slug='tecnico',
            defaults={
                'title': 'Técnico',
                'description': 'Livros técnicos e educacionais'
            }
        )
        
        romance, _ = Category.objects.get_or_create(
            slug='romance',
            defaults={
                'title': 'Romance',
                'description': 'Livros de romance'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Categorias criadas'))
        
        self.stdout.write('Criando produtos...')
        
        # Criar produtos
        products = [
            {
                'title': '1984',
                'description': 'Um romance distópico de George Orwell sobre totalitarismo',
                'price': 29.90,
                'category': ficcao
            },
            {
                'title': 'Python Fluente',
                'description': 'Programação clara, concisa e eficaz com Python',
                'price': 89.90,
                'category': tecnico
            },
            {
                'title': 'Clean Code',
                'description': 'Um manual de práticas ágeis de desenvolvimento',
                'price': 79.90,
                'category': tecnico
            },
            {
                'title': 'O Senhor dos Anéis',
                'description': 'A épica trilogia de fantasia de J.R.R. Tolkien',
                'price': 59.90,
                'category': ficcao
            },
            {
                'title': 'Orgulho e Preconceito',
                'description': 'Romance clássico de Jane Austen',
                'price': 34.90,
                'category': romance
            },
            {
                'title': 'Django for APIs',
                'description': 'Construindo APIs web com Python e Django',
                'price': 69.90,
                'category': tecnico
            },
        ]
        
        for product_data in products:
            Product.objects.get_or_create(
                title=product_data['title'],
                defaults=product_data
            )
        
        self.stdout.write(self.style.SUCCESS('✓ Produtos criados'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Dados de exemplo carregados com sucesso!'))
        self.stdout.write(self.style.WARNING('\nAcesse:'))
        self.stdout.write('  • Admin: http://localhost:8000/admin/')
        self.stdout.write('  • API Products: http://localhost:8000/api/products/')
        self.stdout.write('  • API Categories: http://localhost:8000/api/categories/')
        self.stdout.write(self.style.WARNING('\nCredenciais do admin:'))
        self.stdout.write('  • Username: admin')
        self.stdout.write('  • Password: admin123')
