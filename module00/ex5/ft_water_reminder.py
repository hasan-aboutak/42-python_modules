'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_water_reminder.py                               :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/13 18:26:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/13 18:26:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_water_reminder():
    input_days = int(input("Days since last watering: "))
    if input_days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
