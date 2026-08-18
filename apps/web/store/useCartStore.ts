"use client";
import { create } from "zustand";
import { persist } from "zustand/middleware";
export type CartItem = { key: string; productId: string; name: string; weight: string; grind: string; price: number; quantity: number };
type CartState = { items: CartItem[]; isOpen: boolean; add: (item: Omit<CartItem,"key"|"quantity">) => void; remove: (key:string) => void; setOpen: (isOpen:boolean) => void; total: () => number };
export const useCartStore = create<CartState>()(persist((set,get) => ({ items: [], isOpen:false, setOpen:(isOpen)=>set({isOpen}), add:(item)=>{ const key=`${item.productId}-${item.weight}-${item.grind}`; const found=get().items.find((x)=>x.key===key); set({items: found ? get().items.map((x)=>x.key===key?{...x,quantity:x.quantity+1}:x) : [...get().items,{...item,key,quantity:1}]}); }, remove:(key)=>set({items:get().items.filter((x)=>x.key!==key)}), total:()=>get().items.reduce((sum,item)=>sum+item.price*item.quantity,0) }), { name:"52-coffee-cart" }));
