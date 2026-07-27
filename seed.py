from datetime import datetime, timedelta, timezone

from sqlmodel import Session, select

from main import Campaign, create_db_and_tables, engine

CAMPAIGN_NAMES = [
    "Summer Launch",
    "Black Friday",
    "Cyber Monday",
    "New Year Kickoff",
    "Spring Refresh",
    "Back to School",
    "Holiday Gift Guide",
    "Flash Sale Weekend",
    "Loyalty Rewards Push",
    "Product Hunt Launch",
    "Valentine's Day Special",
    "Easter Promo",
    "Memorial Day Sale",
    "Independence Day Blowout",
    "Labor Day Clearance",
    "Halloween Countdown",
    "Thanksgiving Deals",
    "Winter Wonderland Sale",
    "App Relaunch",
    "Referral Program Boost",
    "Free Shipping Week",
    "Anniversary Sale",
    "Influencer Collab Drop",
    "Email List Growth",
    "Retargeting Blitz",
    "Mobile App Install Push",
    "Customer Feedback Drive",
    "Bundle Deal Promo",
    "Clearance Warehouse Sale",
    "Q4 Revenue Sprint",
]


def seed_campaigns():
    create_db_and_tables()
    with Session(engine) as session:
        existing = session.exec(select(Campaign)).all()
        if len(existing) >= 30:
            print(f"Already have {len(existing)} campaigns, skipping seed.")
            return

        base_date = datetime.now(timezone.utc)
        campaigns = [
            Campaign(name=name, due_date=base_date + timedelta(days=i * 3))
            for i, name in enumerate(CAMPAIGN_NAMES)
        ]
        session.add_all(campaigns)
        session.commit()
        print(f"Inserted {len(campaigns)} campaigns.")


if __name__ == "__main__":
    seed_campaigns()
