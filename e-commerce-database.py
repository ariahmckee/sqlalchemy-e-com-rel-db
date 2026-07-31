from sqlalchemy import (
    create_engine,
    String,
    ForeignKey,
    select
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

from typing import List

# Create SQLite database connection
engine = create_engine('sqlite:///shop.db')

# Create SQLite database connection
Session = sessionmaker(bind=engine)
session = Session()


# Base class for all database models
class Base(DeclarativeBase):
    pass


# User table:
# One user can place many orders
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )

    # One User -> Many Orders
    orders: Mapped[List["Order"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )


# Order table:
# Each order belongs to one user
# Each order can contain multiple products through OrderItem
class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    # Many Orders -> One User
    user: Mapped["User"] = relationship(
        back_populates="orders"
    )

    items: Mapped[List["OrderItem"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan"
    )


# Product table:
# Products can appear in multiple orders
class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    price: Mapped[int] = mapped_column()

    items: Mapped[List["OrderItem"]] = relationship(
        back_populates="product"
    )


# OrderItem table:
# Junction table connecting orders and products
# Stores product quantity and shipping status for each product in an order
class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id")
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    quantity: Mapped[int] = mapped_column()

    shipped: Mapped[bool] = mapped_column(default=False)

    order: Mapped["Order"] = relationship(
        back_populates="items"
    )

    product: Mapped["Product"] = relationship(
        back_populates="items"
    )

# Reset database tables for clean testing
Base.metadata.drop_all(engine)

# Rebuild tables fresh
Base.metadata.create_all(engine)


# Insert sample product data
p1 = Product(name="Keyboard", price=50)
p2 = Product(name="Mouse", price=25)
p3 = Product(name="Monitor", price=525)

session.add_all([p1, p2, p3])
session.commit()


# Insert sample user data
user1 = User(
    name="Reginald",
    email="rego@email.com"
)
user2 = User(
    name="Wellington",
    email="wellie@email.com"
)
user3 = User(
    name="Gertrude",
    email="gertie@email.com"
)

session.add_all([user1, user2, user3])
session.commit()


# Create multiple orders
# Note: one user can have multiple orders
order1 = Order(user=user1)
order2 = Order(user=user1)
order3 = Order(user=user2)
order4 = Order(user=user3)


session.add_all([order1, order2, order3, order4])
session.commit()


# Add products to orders
# This allows multiple products per order with individual quantities
item1 = OrderItem(
    order=order1,
    product=p1,
    quantity=2,
    shipped=False
)

item2 = OrderItem(
    order=order1,
    product=p2,
    quantity=1,
    shipped=True
)

item3 = OrderItem(
    order=order2,
    product=p1,
    quantity=3,
    shipped=False
)

item4 = OrderItem(
    order=order2,
    product=p3,
    quantity=1,
    shipped=True
)

item5 = OrderItem(
    order=order3,
    product=p2,
    quantity=2,
    shipped=False
)

item6 = OrderItem(
    order=order3,
    product=p3,
    quantity=1,
    shipped=True
)

item7 = OrderItem(
    order=order4,
    product=p2,
    quantity=4,
    shipped=False
)

session.add_all([
    item1,
    item2,
    item3,
    item4,
    item5,
    item6,
    item7
])

session.commit()

print("\n================ ALL PRODUCTS ==================")
# Retrieve and display all products
products = session.query(Product).all()

for product in products:
    print(f"{product.name} | ${product.price}")

print("\n=============== CURRENT ORDERS =================")
# Retrieve and display all users, their orders, and purchased products
users = session.query(User).all()

for user in users:
    print(f"\n------------------------------------------------")
    print(f"User: {user.name}")
    print(f"Email: {user.email}")

    for order in user.orders:
        print(f"\nOrder ID: {order.id}")

        for item in order.items:
            print(
                f"{item.product.name} | "
                f"${item.product.price} | "
                f"Qty: {item.quantity} | "
                f"Shipped: {item.shipped}"
            )

    print(f"\nTotal Orders: {len(user.orders)}")

print(f"\n------------------------------------------------")

print("\n============== SHIPPING STATUS =================")
# Display all unshipped items
print("\nUnshipped Orders:")

unshipped_items = session.query(OrderItem).filter_by(shipped=False).all()

for item in unshipped_items:
    print(
        f"Order {item.order.id}: "
        f"{item.product.name} "
        f"(Qty: {item.quantity})"
    )
    
print("\n=============== PRICE  UPDATE ==================")
# Update product price
query = select(Product).where(Product.id == 1)
product = session.execute(query).scalars().first()

product.price = 49
print(f"\n{product.name}'s new price: ${product.price}\n")

# Commit the changes
session.commit()

print("\n=============== DELETE A USER ==================")
# Delete a user by ID
# Related orders/order items are also removed via cascade delete
query = select(User).where(User.id == 1)
user = session.execute(query).scalars().first()

session.delete(user)
session.commit()

print(f"\nUser {user.id} successfully deleted")

print(f"\n========== UPDATED USER-ORDER LIST =============")
# Retrieve and display users, their orders, and purchased products to display the exclusion of the deleted user
users = session.query(User).all()

# Display all users again, showing the exclusion of the deleted user
for user in users:
    print(f"\n------------------------------------------------")
    print(f"User: {user.name}")
    print(f"Email: {user.email}")

    for order in user.orders:
        print(f"\nOrder ID: {order.id}")

        for item in order.items:
            print(
                f"{item.product.name} | "
                f"${item.product.price} | "
                f"Qty: {item.quantity} | "
                f"Shipped: {item.shipped}"
            )

    print(f"\nTotal Orders: {len(user.orders)}")

print("\n================================================")
