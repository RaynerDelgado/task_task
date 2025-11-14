import sys
import os

# Добавляем корневую директорию в путь
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.order_service import OrderService
from services.calculation_service import CalculationService
from storage.repositories.discount_repository import DiscountRepository
from discount_rules.percentage_discount import PercentageDiscountRule
from discount_rules.fixed_discount import FixedDiscountRule
from discount_rules.quantity_discount import QuantityDiscountRule
from discount_rules.category_discount import CategoryDiscountRule
from schemas.order import OrderCreate, OrderItemCreate
from models.discount import DiscountRule as DiscountRuleModel


class Seeder:

    def __init__(self):
        # Создаем новые экземпляры, но используем те же классы
        self.calculation_service = CalculationService()
        self.discount_repository = DiscountRepository()
        self.order_service = OrderService(self.calculation_service)

    def seed_discount_rules(self):
        """Добавляем правила скидок"""
        print("Seeding discount rules...")

        # Очищаем существующие правила
        self.calculation_service.clear_discount_rules()

        # Процентная скидка
        percentage_rule = PercentageDiscountRule(percentage=10,
                                                 min_amount=1000)
        discount_model_1 = DiscountRuleModel(
            name="10% скидка на заказы от 1000",
            rule_type="percentage",
            priority=1,
            config={
                "percentage": 10,
                "min_amount": 1000
            })
        self.discount_repository.create(discount_model_1)
        self.calculation_service.add_discount_rule(percentage_rule)

        # Фиксированная скидка
        fixed_rule = FixedDiscountRule(amount=200, min_amount=1500)
        discount_model_2 = DiscountRuleModel(
            name="200 руб скидка на заказы от 1500",
            rule_type="fixed",
            priority=2,
            config={
                "amount": 200,
                "min_amount": 1500
            })
        self.discount_repository.create(discount_model_2)
        self.calculation_service.add_discount_rule(fixed_rule)

        # Скидка на количество
        quantity_rule = QuantityDiscountRule(percentage=5, min_quantity=3)
        discount_model_3 = DiscountRuleModel(
            name="5% скидка при покупке 3+ товаров",
            rule_type="quantity",
            priority=3,
            config={
                "percentage": 5,
                "min_quantity": 3
            })
        self.discount_repository.create(discount_model_3)
        self.calculation_service.add_discount_rule(quantity_rule)

        # Скидка по категории
        category_rule = CategoryDiscountRule(percentage=15,
                                             category="electronics")
        discount_model_4 = DiscountRuleModel(name="15% скидка на электронику",
                                             rule_type="category",
                                             priority=4,
                                             config={
                                                 "percentage": 15,
                                                 "category": "electronics"
                                             })
        self.discount_repository.create(discount_model_4)
        self.calculation_service.add_discount_rule(category_rule)

        print(
            f"Created {len(self.calculation_service._discount_rules)} discount rules"
        )

    def seed_orders(self):
        """Добавляем тестовые заказы"""
        print("Seeding orders...")

        orders_data = [{
            "user_id":
            "user_1",
            "items": [
                OrderItemCreate(product_id="prod_1",
                                product_name="Ноутбук",
                                quantity=1,
                                price=50000,
                                category="electronics"),
                OrderItemCreate(product_id="prod_2",
                                product_name="Мышь",
                                quantity=2,
                                price=1500,
                                category="electronics")
            ]
        }, {
            "user_id":
            "user_2",
            "items": [
                OrderItemCreate(product_id="prod_3",
                                product_name="Книга",
                                quantity=3,
                                price=500,
                                category="books"),
                OrderItemCreate(product_id="prod_4",
                                product_name="Ручка",
                                quantity=5,
                                price=50,
                                category="office")
            ]
        }, {
            "user_id":
            "user_3",
            "items": [
                OrderItemCreate(product_id="prod_5",
                                product_name="Телефон",
                                quantity=1,
                                price=30000,
                                category="electronics")
            ]
        }, {
            "user_id":
            "user_4",
            "items": [
                OrderItemCreate(product_id="prod_6",
                                product_name="Кофе",
                                quantity=10,
                                price=350,
                                category="food")
            ]
        }]

        created_orders = []
        for order_data in orders_data:
            order_create = OrderCreate(**order_data)
            order = self.order_service.create_order(order_create)
            created_orders.append(order)
            print(
                f"Created order {order.id} for user {order.user_id}, total: {order.total}"
            )

        print(f"Created {len(created_orders)} orders")
        return created_orders

    def run(self):
        """Запуск сидинга"""
        print("Starting database seeding...")

        self.seed_discount_rules()
        self.seed_orders()

        print("Seeding completed successfully!")


if __name__ == "__main__":
    seeder = Seeder()
    seeder.run()
