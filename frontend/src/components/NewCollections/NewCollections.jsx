import React from "react";
import './NewCollections.css';
import new_collection from "../Assets/new_collections.js";
import Item from "../Items/Item";

const NewCollections = () => {
  return (
    <div className="new-collections">
      <h1>NEW ITEMS</h1>
      <hr />
      <div className="collections">
        {new_collection.map((item, i) => (
          <div key={i} className="collection-item">
            <Item
              key={i}
              id={item.id}
              name={item.name}
              image={item.image}
              new_price={item.new_price}
              old_price={item.old_price}
            />
          </div>
        ))}
      </div>
    </div>
  );
}

export default NewCollections;