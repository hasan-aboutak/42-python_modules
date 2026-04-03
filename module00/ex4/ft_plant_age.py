'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_plant_age.py                                    :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/12 20:25:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/12 20:25:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_plant_age():
    input_days = int(input("Enter plant age in days: "))
    if input_days > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
