'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_seed_inventory.py                               :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/13 20:00:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/13 20:00:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print(
            f"{str(seed_type).capitalize()} seeds: {quantity} {unit} available"
        )
    elif unit == "grams":
        print(f"{str(seed_type).capitalize()} seeds: {quantity} {unit} total")
    elif unit == "area":
        print(
            f"{str(seed_type).capitalize()} seeds: covers {quantity} "
            "square meters"
        )
    else:
        print(
            f"{str(seed_type).capitalize()} seeds: {quantity} "
            "Unknown unit type"
        )
