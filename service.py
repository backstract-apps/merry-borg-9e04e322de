from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_rides_id(db: Session, id: int):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    rides_one = query.first()

    rides_one = (
        (rides_one.to_dict() if hasattr(rides_one, "to_dict") else vars(rides_one))
        if rides_one
        else rides_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_one": rides_one},
    }
    return res


async def put_ride_groups_id(db: Session, raw_data: schemas.PutRideGroupsId):
    id: int = raw_data.id
    driver_id: int = raw_data.driver_id
    name: str = raw_data.name
    theme: str = raw_data.theme
    is_recurring: int = raw_data.is_recurring
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RideGroups)
    query = query.filter(and_(models.RideGroups.id == id))
    ride_groups_edited_record = query.first()

    if ride_groups_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "theme": theme,
            "driver_id": driver_id,
            "is_recurring": is_recurring,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(ride_groups_edited_record, key, value)

        db.commit()
        db.refresh(ride_groups_edited_record)

        ride_groups_edited_record = (
            ride_groups_edited_record.to_dict()
            if hasattr(ride_groups_edited_record, "to_dict")
            else vars(ride_groups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ride_groups_edited_record": ride_groups_edited_record},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def get_ride_groups(db: Session):

    query = db.query(models.RideGroups)

    ride_groups_all = query.all()
    ride_groups_all = (
        [new_data.to_dict() for new_data in ride_groups_all]
        if ride_groups_all
        else ride_groups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ride_groups_all": ride_groups_all},
    }
    return res


async def get_rides(db: Session):

    query = db.query(models.Rides)

    rides_all = query.all()
    rides_all = (
        [new_data.to_dict() for new_data in rides_all] if rides_all else rides_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_all": rides_all},
    }
    return res


async def post_rides(db: Session, raw_data: schemas.PostRides):
    driver_id: int = raw_data.driver_id
    group_id: int = raw_data.group_id
    status: str = raw_data.status
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    fare_total: float = raw_data.fare_total

    record_to_be_added = {
        "status": status,
        "group_id": group_id,
        "driver_id": driver_id,
        "fare_total": fare_total,
        "scheduled_start_dt": scheduled_start_dt,
    }
    new_rides = models.Rides(**record_to_be_added)
    db.add(new_rides)
    db.commit()
    db.refresh(new_rides)
    rides_inserted_record = new_rides.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_inserted_record": rides_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_ride_groups(db: Session, raw_data: schemas.PostRideGroups):
    driver_id: int = raw_data.driver_id
    name: str = raw_data.name
    theme: str = raw_data.theme
    is_recurring: int = raw_data.is_recurring
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "theme": theme,
        "driver_id": driver_id,
        "is_recurring": is_recurring,
        "created_at_dt": created_at_dt,
    }
    new_ride_groups = models.RideGroups(**record_to_be_added)
    db.add(new_ride_groups)
    db.commit()
    db.refresh(new_ride_groups)
    ride_groups_inserted_record = new_ride_groups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ride_groups_inserted_record": ride_groups_inserted_record},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    owner_id: int = raw_data.owner_id
    license_plate: str = raw_data.license_plate
    car_type: str = raw_data.car_type
    capacity: int = raw_data.capacity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "capacity": capacity,
        "car_type": car_type,
        "owner_id": owner_id,
        "created_at_dt": created_at_dt,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    license_plate: str = raw_data.license_plate
    car_type: str = raw_data.car_type
    capacity: int = raw_data.capacity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "capacity": capacity,
            "car_type": car_type,
            "owner_id": owner_id,
            "created_at_dt": created_at_dt,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def put_group_memberships_user_id(
    db: Session, raw_data: schemas.PutGroupMembershipsUserId
):
    user_id: int = raw_data.user_id
    group_id: int = raw_data.group_id
    pickup_location: str = raw_data.pickup_location
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))
    group_memberships_edited_record = query.first()

    if group_memberships_edited_record:
        for key, value in {
            "user_id": user_id,
            "group_id": group_id,
            "created_at_dt": created_at_dt,
            "pickup_location": pickup_location,
        }.items():
            setattr(group_memberships_edited_record, key, value)

        db.commit()
        db.refresh(group_memberships_edited_record)

        group_memberships_edited_record = (
            group_memberships_edited_record.to_dict()
            if hasattr(group_memberships_edited_record, "to_dict")
            else vars(group_memberships_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_edited_record": group_memberships_edited_record},
    }
    return res


async def get_group_memberships(db: Session):

    query = db.query(models.GroupMemberships)

    group_memberships_all = query.all()
    group_memberships_all = (
        [new_data.to_dict() for new_data in group_memberships_all]
        if group_memberships_all
        else group_memberships_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_all": group_memberships_all},
    }
    return res


async def get_group_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))

    group_memberships_one = query.first()

    group_memberships_one = (
        (
            group_memberships_one.to_dict()
            if hasattr(group_memberships_one, "to_dict")
            else vars(group_memberships_one)
        )
        if group_memberships_one
        else group_memberships_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_one": group_memberships_one},
    }
    return res


async def post_group_memberships(db: Session, raw_data: schemas.PostGroupMemberships):
    user_id: int = raw_data.user_id
    group_id: int = raw_data.group_id
    pickup_location: str = raw_data.pickup_location
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "group_id": group_id,
        "created_at_dt": created_at_dt,
        "pickup_location": pickup_location,
    }
    new_group_memberships = models.GroupMemberships(**record_to_be_added)
    db.add(new_group_memberships)
    db.commit()
    db.refresh(new_group_memberships)
    group_memberships_inserted_record = new_group_memberships.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "group_memberships_inserted_record": group_memberships_inserted_record
        },
    }
    return res


async def delete_group_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.GroupMemberships)
    query = query.filter(and_(models.GroupMemberships.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        group_memberships_deleted = record_to_delete.to_dict()
    else:
        group_memberships_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_memberships_deleted": group_memberships_deleted},
    }
    return res


async def get_ride_groups_id(db: Session, id: int):

    query = db.query(models.RideGroups)
    query = query.filter(and_(models.RideGroups.id == id))

    ride_groups_one = query.first()

    ride_groups_one = (
        (
            ride_groups_one.to_dict()
            if hasattr(ride_groups_one, "to_dict")
            else vars(ride_groups_one)
        )
        if ride_groups_one
        else ride_groups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ride_groups_one": ride_groups_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_driver: int = raw_data.is_driver
    rating: float = raw_data.rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "rating": rating,
        "is_driver": is_driver,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_driver: int = raw_data.is_driver
    rating: float = raw_data.rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "rating": rating,
            "is_driver": is_driver,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_rides_id(db: Session, id: int):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rides_deleted = record_to_delete.to_dict()
    else:
        rides_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_deleted": rides_deleted},
    }
    return res


async def delete_ride_groups_id(db: Session, id: int):

    query = db.query(models.RideGroups)
    query = query.filter(and_(models.RideGroups.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ride_groups_deleted = record_to_delete.to_dict()
    else:
        ride_groups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ride_groups_deleted": ride_groups_deleted},
    }
    return res


async def put_rides_id(db: Session, raw_data: schemas.PutRidesId):
    id: int = raw_data.id
    driver_id: int = raw_data.driver_id
    group_id: int = raw_data.group_id
    status: str = raw_data.status
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    fare_total: float = raw_data.fare_total

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))
    rides_edited_record = query.first()

    if rides_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "group_id": group_id,
            "driver_id": driver_id,
            "fare_total": fare_total,
            "scheduled_start_dt": scheduled_start_dt,
        }.items():
            setattr(rides_edited_record, key, value)

        db.commit()
        db.refresh(rides_edited_record)

        rides_edited_record = (
            rides_edited_record.to_dict()
            if hasattr(rides_edited_record, "to_dict")
            else vars(rides_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_edited_record": rides_edited_record},
    }
    return res
