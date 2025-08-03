# seed_data.py
from sqlmodel import Session, SQLModel, create_engine, select, text
from app.models.users import Users
from app.models.topics import Topics
from app.models.notes import Notes
from app.models.resources import Resources
from app.models.tags import Tags
from app.models.lut_for_resources import LookUpTable_For_Resources
from app.enums import ResourceTypes, AttachedTypes
from datetime import datetime, timedelta
from random import choice, randrange
from faker import Faker

fake = Faker()
DATABASE_URL = "postgresql://postgres:secret@localhost:5432/py-postgres"
engine = create_engine(DATABASE_URL, echo=True)
now = datetime.now()


def random_date():
    return now - timedelta(days=randrange(30))


def reset_tables(session):
    for model in [LookUpTable_For_Resources, Tags, Notes, Resources, Topics, Users]:
        session.exec(
            text(f'TRUNCATE TABLE "{model.__name__.lower()}" RESTART IDENTITY CASCADE')
        )


def create_users():
    return [
        Users(
            email=fake.unique.email(),
            name=fake.name(),
            is_active=True,
            created_at=random_date(),
        )
        for _ in range(10)
    ]


def create_topics(users):
    return [
        Topics(
            title=fake.sentence(nb_words=4),
            description=fake.text(max_nb_chars=200),
            user_id=choice(users).id,
            created_at=random_date(),
            updated_at=random_date(),
        )
        for _ in range(50)
    ]


def create_notes(topics):
    return [
        Notes(
            content=fake.paragraph(),
            topic_id=choice(topics).id,
            created_at=random_date(),
            updated_at=random_date(),
        )
        for _ in range(50)
    ]


def create_resources(users):
    return [
        Resources(
            title=fake.catch_phrase(),
            url=fake.url(),
            user_id=choice(users).id,
            resource_type=choice(list(ResourceTypes)),
            created_at=random_date(),
            updated_at=random_date(),
        )
        for _ in range(50)
    ]


def create_tags(resources, notes):
    tags = []
    for _ in range(50):
        tag = Tags(
            name=fake.word(),
            created_at=random_date(),
            updated_at=random_date(),
        )
        if choice([True, False]):
            tag.resource_id = choice(resources).id
        else:
            tag.note_id = choice(notes).id
        tags.append(tag)
    return tags


def create_lookup_table(resources, notes, topics):
    records = []
    for _ in range(50):
        resource = choice(resources)
        attached_type = choice(list(AttachedTypes))
        attached_id = (
            choice(notes).id
            if attached_type == AttachedTypes.NOTE
            else choice(topics).id
        )
        records.append(
            LookUpTable_For_Resources(
                resource_id=resource.id,
                attached_id=attached_id,
                attached_type=attached_type,
                created_at=random_date(),
                updated_at=random_date(),
            )
        )
    return records


def main():
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        reset_tables(session)

        users = create_users()
        session.add_all(users)
        session.commit()
        users = session.exec(select(Users)).all()

        topics = create_topics(users)
        session.add_all(topics)
        session.commit()
        topics = session.exec(select(Topics)).all()

        notes = create_notes(topics)
        session.add_all(notes)
        session.commit()
        notes = session.exec(select(Notes)).all()

        resources = create_resources(users)
        session.add_all(resources)
        session.commit()
        resources = session.exec(select(Resources)).all()

        lookups = create_lookup_table(resources, notes, topics)
        session.add_all(lookups)
        session.commit()

        tags = create_tags(resources, notes)
        session.add_all(tags)
        session.commit()


if __name__ == "__main__":
    main()
