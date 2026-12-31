# BloomingDen

BloomingDen is a Django-based plant marketplace where users can discover and purchase plants, create seller shops, list plants for sale, manage orders, and communicate with buyers and sellers.

The project combines an e-commerce experience with a community-oriented plant marketplace.

## Features

### User Management

- User registration and authentication
- Buyer and seller roles
- Vendor and shop profiles

### Marketplace

- Product catalog with categories
- Multiple images per product
- Product search, filtering, and sorting
- Plant marketplace listings
- Seller product management

### Shopping and Orders

- Shopping cart
- Checkout system
- Cash on Delivery
- eSewa sandbox payment integration
- Buyer order management
- Seller order management
- Order status updates

### Communication

- Buyer-seller conversations and messaging
- Product image lightbox
- Django admin panel

### Performance

- Redis caching for homepage collections and product listings
- Cache invalidation using Django signals
- Versioned cache keys for filtered product listings
- Five-minute cache expiration

## Tech Stack

| Category            | Technologies          |
| ------------------- | --------------------- |
| Backend             | Python, Django        |
| Database            | PostgreSQL            |
| Caching             | Redis                 |
| Frontend            | HTML, CSS, JavaScript |
| Media Storage       | Cloudinary            |
| Static Files        | WhiteNoise            |
| Deployment          | Render                |
| Payment Integration | eSewa Sandbox         |

SQLite is used as a local database fallback when `DATABASE_URL` is not configured.

## Redis Caching

BloomingDen uses Redis to reduce repeated database queries for frequently accessed catalog data.

- Homepage collections are cached for five minutes.
- Product listings are cached separately based on search queries, categories, and sorting options.
- Django signals invalidate homepage and product-listing caches when products or product images are created, updated, or deleted.
- Versioned cache keys prevent outdated product-listing entries from being reused after catalog changes.
- A local-memory cache fallback is available when Redis is not configured.

## Project Structure

```text
BloomingDen/
│
├── bloomingden/
│   │
│   ├── bloomingden/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── catalog/
│   │   ├── migrations/
│   │   ├── views/
│   │   ├── templates/
│   │   ├── static/
│   │   ├── models.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── apps.py
│   │   ├── signals.py
│   │   ├── cache_utils.py
│   │   ├── decorators.py
│   │   └── context_processors.py
│   │
│   ├── static/
│   ├── manage.py
│   └── .env.example
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ranju024/BloomingDen.git
cd BloomingDen
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file by copying the example file.

**Windows:**

```bash
copy bloomingden\.env.example bloomingden\.env
```

**Linux/macOS:**

```bash
cp bloomingden/.env.example bloomingden/.env
```

Update the environment variables in `bloomingden/.env` with your configuration.

Important variables include:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `DATABASE_URL`
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`
- `REDIS_URL`
- eSewa sandbox configuration variables

Redis and Cloudinary are optional for local development. Without `REDIS_URL`, Django uses its local-memory cache backend. Without Cloudinary credentials, local file storage is used.

Never commit your actual `.env` file or expose secret credentials.

### 5. Run database migrations

```bash
cd bloomingden
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Payment Integration

BloomingDen currently uses the eSewa sandbox environment for payment testing.

Live payment processing requires a registered merchant account and production credentials.

## Deployment

The application is deployed using Render.

The deployment setup uses:

- Render Web Service for the Django application
- PostgreSQL for database storage
- Cloudinary for media storage
- Redis-compatible Render Key Value for caching
- WhiteNoise for static file serving

## Project Status

BloomingDen is a developed full-stack portfolio project featuring an online plant marketplace, seller and buyer workflows, order management, messaging, and Redis-based caching.
